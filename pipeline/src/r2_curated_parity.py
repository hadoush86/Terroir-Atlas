"""R2 (ta-v10-214) curated template parity, colour normalization, fame neutralization, and food-tag completion.

Imported by pipeline/src/build_curated.py before writing data/curated/*.json and data/web/curated_facets.json so every
routine rebuild reproduces the exact published curated files byte-for-byte.
"""
import re

ACC = '2026-12-27'


def S(url, title, publisher, tier='official'):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': tier}


# Verified official sources for R2 flagship parity additions
SRC_PROSECCO = S('https://www.prosecco.wine/en/prosecco/production-regulation/', 'Production regulation', 'Consorzio Tutela Prosecco DOC')
SRC_NZ_MARL = S('https://www.nzwine.com/en/regions/marlborough/', 'Marlborough Wine Region', 'New Zealand Winegrowers (nzwine.com)')
SRC_NAPA = S('https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-9/subpart-C/section-9.23', '27 CFR § 9.23 Napa Valley', 'Electronic Code of Federal Regulations (TTB)')
SRC_BAROSSA = S('https://www.wineaustralia.com/labelling/register-of-protected-gis-and-other-terms/geographical-indications/barossa-valley', 'Barossa Valley GI', 'Wine Australia')
SRC_MENDOZA = S('https://www.argentina.gob.ar/inv/vinos/estadisticas/indicaciones-geograficas', 'Indicaciones Geográficas y Denominaciones de Origen', 'Instituto Nacional de Vitivinicultura (INV), Argentina')
SRC_VDV = S('https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/pedidos-de-indicacao-geografica-no-brasil', 'Indicações Geográficas — Vale dos Vinhedos DO', 'INPI (Instituto Nacional da Propriedade Industrial), Brazil')
SRC_OKANAGAN = S('https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/79_2018', 'Wines of Marked Quality Regulation (B.C. Reg. 79/2018)', 'Government of British Columbia')
SRC_YANTAI = S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', 'Yantai Pu Tao Jiu (PGI)', 'European Commission eAmbrosia')
SRC_MOSEL = S('https://www.winesofgermany.com/our-regions', 'Our regions — Mosel', 'Deutsches Weininstitut (Wines of Germany)')
SRC_RIOJA = S('https://riojawine.com/en-us/the-designation/history/', 'History & Classification', 'Consejo Regulador DOCa Rioja')
SRC_BORDEAUX = S('https://www.bordeaux.com/en/designations/bordeaux-bordeaux-superieur-and-cremant/', 'Bordeaux, Bordeaux Supérieur and Crémant', 'Conseil Interprofessionnel du Vin de Bordeaux (CIVB)')
SRC_BOURGOGNE = S('https://www.bourgogne-wines.com/our-expertise/a-story-of-terroir/the-appellations/', 'The appellations of Bourgogne', 'BIVB (Bureau Interprofessionnel des Vins de Bourgogne)')
SRC_CHAMPAGNE = S('https://www.champagne.fr/en/about-champagne/the-champagne-appellation', 'The Champagne appellation', 'Comité Champagne')
SRC_CDP = S('https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-chateauneuf-du-pape', 'AOC Châteauneuf-du-Pape', 'Inter Rhône')
SRC_CDR = S('https://www.vins-rhone.com/en/rhone-valley-vineyards/appellations/aoc-cotes-du-rhone', 'AOC Côtes du Rhône', 'Inter Rhône')
SRC_HERMITAGE = S('https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-hermitage', 'Côtes du Rhône Cru AOC Hermitage', 'Inter Rhône')
SRC_MUSCADET = S('https://www.vinsdeloire.fr/en/appellations/muscadet-sevre-et-maine', 'AOC Muscadet Sèvre et Maine', 'InterLoire (Vins de Loire)')
SRC_PAUILLAC = S('https://www.bordeaux.com/en/designations/pauillac/', 'AOC Pauillac', 'Conseil Interprofessionnel du Vin de Bordeaux (CIVB)')
SRC_SANCERRE = S('https://www.vins-centre-loire.com/en/appellations/sancerre/', 'AOC Sancerre', 'BIVC (Bureau Interprofessionnel des Vins du Centre)')
SRC_BAROLO = S('https://www.langhevini.it/en/le-denominazioni-tutelate-dal-consorzio/barolo-docg/', 'Barolo DOCG', 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani')
SRC_CHIANTI = S('https://www.consorziovinochianti.it/en/chianti-docg/', 'Chianti DOCG', 'Consorzio Vino Chianti')
SRC_CHIANTI_CL = S('https://www.chianticlassico.com/en/consortium/history-of-chianti-classico/', 'History & Classification of Chianti Classico', 'Consorzio Vino Chianti Classico')
SRC_STELLENBOSCH = S('https://www.sawis.co.za/cert/download/Districts_and_Wards.pdf', 'Wine of Origin Districts and Wards', 'South African Wine Industry Information & Systems (SAWIS)')

MISSING_AREA = {
    'it-prosecco': {
        'text': 'Nine provinces across Veneto and Friuli Venezia Giulia in northeastern Italy, lying between the Dolomites and the Adriatic Sea (Belluno, Gorizia, Padua, Pordenone, Treviso, Trieste, Udine, Venice and Vicenza), with 28,100 ha of planted vineyards (Consorzio, 2025).',
        'src': [SRC_PROSECCO],
    },
    'nz-marlborough': {
        'text': 'Almost 31,000 ha of vines (roughly 75% of New Zealand’s total vineyard area) across the Wairau Valley, Southern Valleys and Awatere Valley at the northeastern tip of the South Island, combining a cool, high-sunshine climate with low rainfall and free-draining soils.',
        'src': [SRC_NZ_MARL],
    },
}

MISSING_GRAPES = {
    'ar-mendoza': {
        'text': 'Malbec leads Mendoza’s plantings by a wide margin, alongside Bonarda, Cabernet Sauvignon, Syrah, Cabernet Franc, Chardonnay and Torrontés; Argentine I.G. rules fix origin rather than restricting grape varieties.',
        'src': [SRC_MENDOZA],
    },
    'au-barossa-valley': {
        'text': 'Shiraz dominates plantings, followed by Cabernet Sauvignon, Grenache, Mataro (Mourvèdre), Riesling and Semillon; Australian GI rules set geographical origin rather than a mandatory grape list.',
        'src': [SRC_BAROSSA],
    },
    'br-vale-dos-vinhedos': {
        'text': 'DO Vale dos Vinhedos restricts red wines to Merlot (varietal or ≥60% in blends with Cabernet Sauvignon, Cabernet Franc and Tannat), white wines to Chardonnay (varietal or ≥60% with Riesling Itálico), and traditional-method sparkling wines to Chardonnay and/or Pinot Noir (with up to 20% Riesling Itálico).',
        'src': [SRC_VDV],
    },
    'fr-hermitage': {
        'text': 'Red Hermitage is based on Syrah (with up to 15% Marsanne and/or Roussanne permitted as co-fermented accessory varieties); white Hermitage and vin de paille are made exclusively from Marsanne and Roussanne.',
        'src': [SRC_HERMITAGE],
    },
    'fr-pauillac': {
        'text': 'Permitted red varieties are Cabernet Sauvignon (dominant in most blends), Merlot, Cabernet Franc, Petit Verdot, Malbec (Cot) and Carmenère.',
        'src': [SRC_PAUILLAC],
    },
    'it-barolo': {
        'text': '100% Nebbiolo under the Barolo DOCG disciplinare; no other grape varieties are permitted.',
        'src': [SRC_BAROLO],
    },
    'it-chianti': {
        'text': 'Minimum 70% Sangiovese (75% for Colli Senesi), with up to 30% other authorised Tuscan red varieties (such as Canaiolo, Colorino, Cabernet Sauvignon or Merlot) and up to 10% authorised white varieties.',
        'src': [SRC_CHIANTI],
    },
    'it-chianti-classico': {
        'text': 'Minimum 80% Sangiovese, with up to 20% other authorised red varieties (native such as Canaiolo and Colorino, or international such as Cabernet Sauvignon and Merlot); white grapes have been prohibited since the 2006 vintage.',
        'src': [SRC_CHIANTI_CL],
    },
    'us-napa-valley': {
        'text': 'Cabernet Sauvignon leads plantings, followed by Chardonnay, Merlot, Sauvignon Blanc, Pinot Noir and Zinfandel; US AVA rules govern geographic origin (≥85% from Napa Valley) rather than permitted grape varieties.',
        'src': [SRC_NAPA],
    },
    'za-stellenbosch': {
        'text': 'Cabernet Sauvignon, Shiraz, Merlot, Pinotage, Chenin Blanc and Sauvignon Blanc lead district plantings; South African Wine of Origin rules certify geographical origin and cultivar claims rather than restricting varieties.',
        'src': [SRC_STELLENBOSCH],
    },
}

MISSING_LEVELS = {
    'ar-mendoza': {'text': 'Provincial Indicación Geográfica (I.G.) under Ley 25.163; encompasses sub-regional I.G.s (such as Valle de Uco and Luján de Cuyo) and two Denominaciones de Origen Controlada (Luján de Cuyo D.O.C. and San Rafael D.O.C.).', 'src': [SRC_MENDOZA]},
    'au-barossa-valley': {'text': 'Registered Geographical Indication (Region) within the Barossa Zone of South Australia; Australian GI law defines geographic boundaries without an official quality-tier hierarchy.', 'src': [SRC_BAROSSA]},
    'br-vale-dos-vinhedos': {'text': 'Denominação de Origem (DO, registered by INPI in 2012) with strict varietal, yield and winemaking rules; operates alongside the broader Indicação de Procedência (IP, 2002).', 'src': [SRC_VDV]},
    'ca-okanagan-valley': {'text': 'British Columbia VQA Geographical Indication (GI) under B.C. Reg. 79/2018, encompassing official sub-GIs (such as Golden Mile Bench, Naramata Bench and Okanagan Falls); also protected as a UK GI.', 'src': [SRC_OKANAGAN]},
    'cn-yantai-pu-tao-jiu': {'text': 'Protected Geographical Indication (PGI) registered in China and protected in the EU under the EU–China Geographical Indications Agreement.', 'src': [SRC_YANTAI]},
    'de-mosel': {'text': 'German Protected Designation of Origin (g.U. / Qualitätswein & Prädikatswein — Kabinett, Spätlese, Auslese, Beerenauslese, Trockenbeerenauslese, Eiswein) divided into six Bereiche and 524 single vineyard sites (Einzellagen).', 'src': [SRC_MOSEL]},
    'es-rioja': {'text': 'Spain’s first Denominación de Origen Calificada (DOCa, 1991; DO 1925), structured by ageing categories (Genérico, Crianza, Reserva, Gran Reserva) and geographic tiers (Zone — Rioja Alta, Rioja Alavesa, Rioja Oriental — Vino de Municipio and Viñedo Singular).', 'src': [SRC_RIOJA]},
    'fr-bordeaux': {'text': 'Regional AOC/AOP (red, white, rosé, clairet) alongside Bordeaux Supérieur; serves as the regional base beneath Bordeaux’s sub-regional and communal appellations.', 'src': [SRC_BORDEAUX]},
    'fr-bourgogne': {'text': 'Regional AOC/AOP at the base of Burgundy’s four-tier appellation pyramid (Régionale, Village, Premier Cru, Grand Cru), including named geographical denominations (DGC).', 'src': [SRC_BOURGOGNE]},
    'fr-champagne': {'text': 'Single AOC/AOP covering the delimited Champagne zone; individual villages are historically rated on the échelle des crus (Grand Cru and Premier Cru), though all wines share the Champagne appellation.', 'src': [SRC_CHAMPAGNE]},
    'fr-chateauneuf-du-pape': {'text': 'Single Côtes du Rhône Cru AOC/AOP (recognised 1936) with no Premier Cru or Grand Cru sub-tiers.', 'src': [SRC_CDP]},
    'fr-cotes-du-rhone': {'text': 'Regional AOC/AOP (recognised 1937) sitting beneath Côtes du Rhône Villages, named village appellations and the 17 Côtes du Rhône Crus.', 'src': [SRC_CDR]},
    'fr-hermitage': {'text': 'Single Northern Rhône Cru AOC/AOP (recognised 4 March 1937) with no official vineyard rank hierarchy, though historic lieux-dits (such as Les Bessards and Le Méal) may appear on labels.', 'src': [SRC_HERMITAGE]},
    'fr-muscadet-sevre-et-maine': {'text': 'Sub-regional Muscadet AOC/AOP (recognised 1936), with sur lie ageing designation and seven recognised Crus Communaux (such as Clisson, Gorges and Le Pallet) requiring longer lees ageing.', 'src': [SRC_MUSCADET]},
    'fr-pauillac': {'text': 'Communal Haut-Médoc AOC/AOP (recognised 1936) for dry red wines only; 18 estates inside the commune are ranked in the separate 1855 Classification of the Médoc.', 'src': [SRC_PAUILLAC]},
    'fr-sancerre': {'text': 'Single communal AOC/AOP (white recognised 1936; red and rosé 1959) with no official Premier Cru or Grand Cru classification.', 'src': [SRC_SANCERRE]},
    'it-barolo': {'text': 'DOCG (1980; DOC 1966) in two ageing levels — Barolo (≥38 months, 18 in wood) and Barolo Riserva (≥62 months, 18 in wood) — plus official MGA (Menzioni Geografiche Aggiuntive) single-vineyard designations.', 'src': [SRC_BAROLO]},
    'it-chianti': {'text': 'DOCG (1984; DOC 1967) covering base Chianti, Superiore, Riserva and seven official sub-zones (Colli Aretini, Colli Fiorentini, Colli Senesi, Colline Pisane, Montalbano, Montespertoli and Rùfina); separate from Chianti Classico DOCG.', 'src': [SRC_CHIANTI]},
    'it-chianti-classico': {'text': 'Independent DOCG (1996) structured into three quality tiers — Annata, Riserva (≥24 months ageing) and Gran Selezione (≥30 months ageing, estate grapes) — with 11 optional UGA (Unità Geografiche Aggiuntive) village designations.', 'src': [SRC_CHIANTI_CL]},
    'nz-marlborough': {'text': 'Registered Geographical Indication (GI) under New Zealand’s Geographical Indications (Wine and Spirits) Registration Act; defines origin without an official vineyard ranking.', 'src': [SRC_NZ_MARL]},
    'us-napa-valley': {'text': 'American Viticultural Area (AVA, 27 CFR § 9.23, established 1981) containing 17 nested sub-AVAs; US AVA law certifies geographic origin (≥85% grapes from the AVA) rather than quality tiers.', 'src': [SRC_NAPA]},
    'za-stellenbosch': {'text': 'Wine of Origin District within the Coastal Region, subdivided into official Wards (such as Simonsberg-Stellenbosch, Jonkershoek Valley, Banghoek and Bottelary); certifies origin without quality rankings.', 'src': [SRC_STELLENBOSCH]},
}

# Exact neutralizations for all 29 fame-adjective hits in data/curated/*.json
FAME_FIXES = [
    ('prized for deep colour', 'noted for deep colour'),
    ('It is also famous for sweet wines:', 'It also produces notable sweet wines:'),
    ('world-renowned botrytised sweet white', 'botrytised sweet white'),
    ('viticulture famous for Wiener Gemischter Satz', 'viticulture centred on Wiener Gemischter Satz'),
    ('mountain GI famed for peppery Shiraz', 'mountain GI known for peppery Shiraz'),
    ('Dézaley, the most famous part of Lavaux', 'Dézaley, a flagship part of Lavaux'),
    ('two small, prized places inside it', 'two small, steeply terraced places inside it'),
    ('famous for its clear skies and observatories', 'known for its clear skies and observatories'),
    ('with famous red slaty-sandy Rotliegendes soils', 'with red slaty-sandy Rotliegendes soils'),
    ('The area is famous for its sweet wines', 'The area is long associated with sweet wines'),
    ('Iconic white calcareous “albariza” soil', 'Distinctive white calcareous “albariza” soil'),
    ('famous for La Geria’s hand-dug hollows', 'known for La Geria’s hand-dug hollows'),
    ('appellation renowned as a leading centre', 'appellation established as a leading centre'),
    ('famed for aromatic, peppery Sciaccarello', 'known for aromatic, peppery Sciaccarello'),
    ('The famous rounded stones store', 'The rounded river stones (galets roulés) store'),
    ('have been famous since the 18th century', 'have been documented since the 18th century'),
    ('the most northerly of the famous Médoc villages', 'the most northerly of the four main Haut-Médoc villages'),
    ('Its two most famous hills, Roche aux Moines', 'Its two distinct hillside enclaves, Roche aux Moines'),
    ('Greece’s most celebrated dessert-wine PDO', 'Greece’s historic sweet-wine PDO'),
    ('wine district, renowned for structured', 'wine district, known for structured'),
    ('Aszú, the famous sweet wine:', 'Aszú, the traditional botrytised sweet wine:'),
    ('appellation celebrated for pure single-varietal', 'appellation known for pure single-varietal'),
    ('Merlot from Kikyogahara made the region famous.', 'Merlot from Kikyogahara established the region’s modern reputation.'),
    ('alongside the famous underground galleries', 'alongside the extensive underground limestone galleries'),
    ('Pinot Noir made the village famous.', 'Pinot Noir established the village’s wine profile.'),
    ('Roast suckling pig is the famous local dish with Baga.', 'Roast suckling pig (leitão) is the traditional local dish with Baga.'),
    ('west of Sintra celebrated for ungrafted', 'west of Sintra known for ungrafted'),
    ('Bucelas, Colares and Carcavelos are the most famous.', 'Bucelas, Colares and Carcavelos are the best-known historic DOCs.'),
    ('renowned locally for Refošk', 'known locally for Refošk'),
]

FAME_RE = re.compile(
    r'\b(famous|famed|renowned|legendary|iconic|prestigious|celebrated|world-famous|acclaimed|revered|storied|illustrious|world-renowned|beloved|coveted|prized|fabulous)\b',
    re.I,
)

DESSERT_RE = re.compile(
    r'\b(desserts?|pastr(?:y|ies)|cakes?|tarts?|chocolate|puddings?|tiramisu|baklava|panettone|strudel|cr[eè]me br[uû]l[eé]e|ice cream|sorbets?|cheesecake|sweet pie|blueberry pie|lemon tart|fruit pie)\b',
    re.I,
)

# Canonical colour vocabulary normalizer (167 raw variants -> compact, consistent set)
def normalize_colour(raw):
    if not raw or not isinstance(raw, str):
        return raw
    low = re.sub(r'\s+', ' ', raw.strip()).lower()
    has_red = bool(re.search(r'\b(red|reds|ruby|tawny)\b', low))
    has_white = bool(re.search(r'\b(white|whites|straw|golden|gold|yellow)\b', low))
    has_rose = bool(re.search(r'\b(ros[eé]|chiaretto)\b', low))
    has_amber = bool(re.search(r'\b(amber|orange|mahogany|ebony|dark brown)\b', low))
    has_spark = bool(re.search(r'\b(sparkling|spumante|frizzante|fizzy)\b', low))
    has_sweet = bool(re.search(r'\b(sweet|icewine|passito|tostado|late-harvest|vin de paille|noble)\b', low))
    has_fort = bool(re.search(r'\b(fortified|generoso|rancio)\b', low))
    # Preserve "Mostly ..." lead when source clearly indicates one dominant colour
    mostly_red = bool(re.match(r'^(mostly|predominantly)\s+red|^red\s*\((?:about|approx|predominantly|over|~)?\s*(?:8\d|9\d)|^red,\s+with\s+(?:a little|some)', low))
    mostly_white = bool(re.match(r'^(mostly|predominantly)\s+white|^white\s*\((?:about|approx|predominantly|over|~)?\s*(?:8\d|9\d)|^white,\s+with\s+(?:a little|some)|^white only for', low))
    mostly_rose = bool(re.match(r'^mostly\s+(?:pale\s+)?ros[eé]', low))
    mostly_spark = bool(re.match(r'^mostly\s+sparkling|^sparkling|^white,\s+nearly always sparkling', low))

    colours = []
    if has_red: colours.append('red')
    if has_white: colours.append('white')
    if has_rose: colours.append('rosé')
    if has_amber and not (has_red and has_white): colours.append('amber')
    # Order white-first when raw starts with white
    if low.startswith(('white', 'mostly white', 'dry white', 'sweet white', 'golden')) and 'white' in colours and 'red' in colours:
        colours = ['white', 'red'] + [c for c in colours if c not in ('white', 'red')]
    if mostly_rose and 'rosé' in colours:
        colours = ['rosé'] + [c for c in colours if c != 'rosé']

    extras = []
    if has_spark: extras.append('sparkling')
    if has_fort: extras.append('fortified')
    elif has_sweet and not (len(colours) == 1 and colours[0] == 'white' and not has_spark):
        extras.append('sweet')

    if mostly_spark and has_spark:
        if colours:
            body = 'Sparkling (' + ', '.join(colours) + ')'
        else:
            body = 'Sparkling'
        if has_sweet and 'sweet' not in body: body += ' and sweet'
        return body

    if len(colours) == 1 and colours[0] == 'white' and has_sweet and not has_spark and not has_fort and 'dry' not in low:
        return 'Sweet white'

    if has_fort and not has_red and not has_white:
        return 'Fortified'

    parts = list(colours) + extras
    if not parts:
        return raw.strip()[0].upper() + raw.strip()[1:]

    if len(parts) == 1:
        res = parts[0]
    elif len(parts) == 2:
        res = f'{parts[0]} and {parts[1]}'
    else:
        res = ', '.join(parts[:-1]) + f' and {parts[-1]}'

    if mostly_red and len(parts) > 1 and parts[0] == 'red':
        res = 'Mostly red; also ' + (parts[1] if len(parts) == 2 else ', '.join(parts[1:-1]) + f' and {parts[-1]}')
    elif mostly_white and len(parts) > 1 and parts[0] == 'white':
        res = 'Mostly white; also ' + (parts[1] if len(parts) == 2 else ', '.join(parts[1:-1]) + f' and {parts[-1]}')
    elif mostly_rose and len(parts) > 1 and parts[0] == 'rosé':
        res = 'Mostly rosé; also ' + (parts[1] if len(parts) == 2 else ', '.join(parts[1:-1]) + f' and {parts[-1]}')
    return res[0].upper() + res[1:]


def upgrade_http_in_obj(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == 'url' and isinstance(v, str) and v.startswith('http://www.vigno.org/'):
                obj[k] = 'https://' + v[7:]
            else:
                upgrade_http_in_obj(v)
    elif isinstance(obj, list):
        for item in obj:
            upgrade_http_in_obj(item)


def apply(C):
    for rid, c in C.items():
        # 1. Fill missing area (2), grapes (10), levels (22)
        if 'area' not in c and rid in MISSING_AREA:
            c['area'] = MISSING_AREA[rid]
        if 'grapes' not in c and rid in MISSING_GRAPES:
            c['grapes'] = MISSING_GRAPES[rid]
        if 'levels' not in c and rid in MISSING_LEVELS:
            c['levels'] = MISSING_LEVELS[rid]

        # 2. Ensure foods key exists on all 437 + fix Cachapoal + add dessert tag
        if 'foods' not in c:
            c['foods'] = []
        if rid == 'cl-valle-del-cachapoal':
            c['foods'] = ['meat', 'seafood', 'veg']
        food_txt = c.get('food', {}).get('text', '') if isinstance(c.get('food'), dict) else ''
        if food_txt and not food_txt.startswith('Not available') and DESSERT_RE.search(food_txt):
            if 'dessert' not in c['foods']:
                c['foods'] = list(c['foods']) + ['dessert']

        # 3. Fix missing general:True on general-guide serving rows
        if rid == 'fr-savennieres' and isinstance(c.get('temp'), dict):
            c['temp'] = {**c['temp'], 'general': True}

        # 4. Normalize colour vocabulary
        if 'colour' in c:
            c['colour'] = normalize_colour(c['colour'])

        # 5. Neutralize fame adjectives across all text fields
        for k, v in list(c.items()):
            if k in ('id', 'kind', 'checked'):
                continue
            if isinstance(v, dict) and isinstance(v.get('text'), str):
                t = v['text']
                for old, new in FAME_FIXES:
                    if old in t:
                        t = t.replace(old, new)
                if t != v['text']:
                    c[k] = {**v, 'text': t}

        # 6. Upgrade verified http:// -> https:// in curated sources
        upgrade_http_in_obj(c)

        # 7. Gate assertion: zero fame adjectives may remain in curated text
        for k, v in c.items():
            if k in ('id', 'kind', 'checked'):
                continue
            txt = v.get('text', '') if isinstance(v, dict) else (v if isinstance(v, str) else '')
            m = FAME_RE.search(txt)
            assert not m, f'{rid}.{k}: fame adjective {m.group(0)!r} not allowed in curated copy'
