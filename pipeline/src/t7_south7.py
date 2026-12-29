"""Tier 7, seventh list, group 41 (27 Dec 2026): eighteen Southern Hemisphere GI/WO/DO/IG/IP appellations (671 curated total — Seventh List complete).

Australia (5): Mount Barker (WA), Padthaway (SA), Alpine Valleys (VIC), Hilltops (NSW), Goulburn Valley (VIC).
New Zealand (3): Matakana (Auckland), Gladstone (Wairarapa), Northland.
South Africa (4): Polkadraai Hills WO, Banghoek WO, Upper Hemel-en-Aarde Valley WO, Wellington WO.
Chile (3): Pirque (Maipo), Marchigüe (Colchagua), Valle del Huasco (Atacama).
Argentina (2): Los Chacayes IG (Uco Valley), San Rafael IG (Mendoza).
Brazil (1): Vale do São Francisco IP (Pernambuco / Bahia).

Run after t7_na7.py, before build_curated.py. Safe to run again: every value is set, not appended.
All Wine Australia, IPONZ, SAWIS, BCN LeyChile (Decreto 464), INV Argentina and INPI Brazil
records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
import doc_only
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

AU_GI = S(
    'https://wineaustralia.com/labelling/register-of-protected-gis-and-other-terms/geographical-indications',
    'Register of Protected GIs and Other Terms: Australian geographical indications',
    'Wine Australia (Geographical Indications Committee register)'
)
AU_BLEND = S(
    'https://www.wineaustralia.com/labelling/further-information/the-blending-rules',
    'The blending rules (Wine Australia Regulations)',
    'Wine Australia'
)
NZ_IPONZ = S(
    'https://www.iponz.govt.nz/get-ip/geographical-indications/register/downloadExport',
    'New Zealand Geographical Indications Register (export)',
    'Intellectual Property Office of New Zealand (IPONZ)'
)
ZA_SAWIS = S(
    'https://www.sawis.co.za/cert/download/Production_areas.pdf',
    'Production Areas Defined in Terms of the Wine of Origin Scheme (Liquor Products Act 60 of 1989)',
    'South African Wine Industry Information & Systems (SAWIS)'
)
CL_464 = S(
    'https://www.bcn.cl/leychile/navegar?idNorma=13601',
    'Decreto 464 de 1994 (Ministerio de Agricultura): Zonificación Vitícola de Chile (consolidated text, in Spanish)',
    'Biblioteca del Congreso Nacional de Chile (LeyChile)'
)
AR_INV = S(
    'https://www.argentina.gob.ar/sites/default/files/2022/04/i.g._y_d.o.c._de_la_republica_argentina.pdf',
    'Indicaciones Geográficas y Denominaciones de Origen reconocidas y protegidas de la República Argentina',
    'Instituto Nacional de Vitivinicultura (INV), Argentina'
)
BR_VSF = S(
    'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/ValedoSoFrancisco.pdf',
    'INPI Technical Sheet: Indicação de Procedência Vale do São Francisco (BR402020000021-3)',
    'Instituto Nacional da Propriedade Industrial (INPI), Brazil'
)

SOUTH7 = {
    'au-mount-barker': {
        'year': None,
        'history': (
            'Mount Barker is a cool-continental sub-region of the Great Southern GI in Western Australia, centred north of Albany around the Plantagenet Shire. Entered on the Wine Australia Register of Protected GIs on 15 August 1997, its gravelly loam over lateritic soils and long ripening season favour crisp Riesling, peppery Shiraz, Cabernet Sauvignon and Pinot Noir.',
            [(1997, 'Entered on the Wine Australia Register of Protected GIs (15 August 1997)')],
            [AU_GI, AU_BLEND],
        ),
        'search': ['Mount Barker', 'Mount Barker GI', 'Mount Barker WA'],
    },
    'au-padthaway': {
        'year': None,
        'history': (
            'Padthaway sits in South Australia’s Limestone Coast Zone immediately north of Coonawarra, sharing similar ancient marine-ridge terra rossa over limestone soils. Entered on the Wine Australia Register of Protected GIs on 29 November 1999, its gently sloping sandy-loam and red-clay ridges produce Chardonnay, Shiraz and Cabernet Sauvignon.',
            [(1999, 'Entered on the Wine Australia Register of Protected GIs (29 November 1999)')],
            [AU_GI, AU_BLEND],
        ),
        'search': ['Padthaway', 'Padthaway GI', 'Padthaway South Australia'],
    },
    'au-alpine-valleys': {
        'year': None,
        'history': (
            'Alpine Valleys spans the Ovens, Buffalo, Buckland and Kiewa river valleys in north-eastern Victoria at the foothills of the Victorian Alps. Entered on the Wine Australia Register of Protected GIs on 29 November 1999, cool mountain air drainage and deep alluvial soils support Chardonnay, Pinot Noir, Prosecco, Pinot Grigio and Italian red varieties.',
            [(1999, 'Entered on the Wine Australia Register of Protected GIs (29 November 1999)')],
            [AU_GI, AU_BLEND],
        ),
        'search': ['Alpine Valleys', 'Alpine Valleys GI', 'Alpine Valleys Victoria'],
    },
    'au-hilltops': {
        'year': None,
        'history': (
            'Hilltops occupies elevated undulating country around the town of Young in the South West Slopes of New South Wales, at roughly 450–600 m altitude. Entered on the Wine Australia Register of Protected GIs on 9 February 1998, deep red granite-derived soils and wide diurnal shifts produce structured Cabernet Sauvignon, Shiraz and Nebbiolo.',
            [(1998, 'Entered on the Wine Australia Register of Protected GIs (9 February 1998)')],
            [AU_GI, AU_BLEND],
        ),
        'search': ['Hilltops', 'Hilltops GI', 'Hilltops NSW'],
    },
    'au-goulburn-valley': {
        'year': None,
        'history': (
            'Goulburn Valley lies in Central Victoria along the Goulburn River corridor around Seymour, Nagambie and Shepparton, encompassing the Nagambie Lakes sub-region. Entered on the Wine Australia Register of Protected GIs on 29 November 1999, warm sunny days and river-moderated nights suit Shiraz, Marsanne, Viognier, Roussanne and Cabernet Sauvignon.',
            [(1999, 'Entered on the Wine Australia Register of Protected GIs (29 November 1999)')],
            [AU_GI, AU_BLEND],
        ),
        'search': ['Goulburn Valley', 'Goulburn Valley GI', 'Goulburn Valley Victoria'],
    },
    'nz-matakana': {
        'year': None,
        'history': (
            'Matakana is a coastal wine geographical indication north of Auckland on New Zealand’s North Island, bordering the Hauraki Gulf. Registered on the New Zealand Geographical Indications Register in 2018 under the Geographical Indications (Wine and Spirits) Registration Act 2006, its maritime warmth and clay hills suit Syrah, Bordeaux red blends and Pinot Gris.',
            [(2018, 'Registered under the New Zealand Geographical Indications (Wine and Spirits) Registration Act 2006')],
            [NZ_IPONZ],
        ),
        'search': ['Matakana', 'Matakana GI', 'Matakana Auckland'],
    },
    'nz-gladstone': {
        'year': None,
        'history': (
            'Gladstone sits along the Ruamahanga River terraces in the Wairarapa region of New Zealand’s southern North Island, northeast of Martinborough. Registered on the New Zealand Geographical Indications Register in 2019 under the 2006 Act, stony free-draining river gravels and cool dry autumns support Pinot Noir, Sauvignon Blanc and Pinot Gris.',
            [(2019, 'Registered under the New Zealand Geographical Indications (Wine and Spirits) Registration Act 2006')],
            [NZ_IPONZ],
        ),
        'search': ['Gladstone', 'Gladstone GI', 'Gladstone Wairarapa'],
    },
    'nz-northland': {
        'year': None,
        'history': (
            'Northland is New Zealand’s northernmost wine geographical indication, occupying the narrow subtropical peninsula north of Auckland around Kerikeri, Bay of Islands and Whangārei. Registered on the New Zealand Geographical Indications Register in 2018 under the 2006 Act, warm coastal conditions ripen Syrah, Merlot, Cabernet Sauvignon, Chardonnay and Pinot Gris.',
            [(2018, 'Registered under the New Zealand Geographical Indications (Wine and Spirits) Registration Act 2006')],
            [NZ_IPONZ],
        ),
        'search': ['Northland', 'Northland GI', 'Northland New Zealand'],
    },
    'za-polkadraai-hills': {
        'year': None,
        'history': (
            'Polkadraai Hills is a Wine of Origin ward on the western side of Stellenbosch in South Africa’s Coastal Region, facing False Bay across decomposed granite hills. Demarcated under the South African Wine of Origin Scheme (Liquor Products Act 60 of 1989), cooling sea breezes temper afternoon heat for Chenin Blanc, Sauvignon Blanc, Syrah and Cabernet Sauvignon.',
            [],
            [ZA_SAWIS],
        ),
        'search': ['Polkadraai Hills', 'Polkadraai Hills WO', 'Polkadraai Stellenbosch'],
    },
    'za-banghoek': {
        'year': None,
        'history': (
            'Banghoek is an elevated Wine of Origin ward nestled between the Simonsberg and Groot Drakenstein mountains on the eastern edge of Stellenbosch, South Africa. Demarcated under the Wine of Origin Scheme (Liquor Products Act 60 of 1989), higher altitudes, cool mountain nights and weathered granite soils support Chardonnay, Sauvignon Blanc and Cabernet Sauvignon.',
            [],
            [ZA_SAWIS],
        ),
        'search': ['Banghoek', 'Banghoek WO', 'Banghoek Stellenbosch'],
    },
    'za-upper-hemel-en-aarde-valley': {
        'year': None,
        'history': (
            'Upper Hemel-en-Aarde Valley is a Wine of Origin ward in the Walker Bay district of South Africa’s Cape South Coast, lying between the coastal Hemel-en-Aarde Valley and inland Hemel-en-Aarde Ridge wards. Demarcated under the Wine of Origin Scheme (Liquor Products Act 60 of 1989), decomposed granite slopes and Atlantic breezes suit Pinot Noir and Chardonnay.',
            [],
            [ZA_SAWIS],
        ),
        'search': ['Upper Hemel-en-Aarde Valley', 'Upper Hemel-en-Aarde WO', 'Upper Hemel en Aarde'],
    },
    'za-wellington': {
        'year': None,
        'history': (
            'Wellington is a Wine of Origin district in South Africa’s Coastal Region, situated northeast of Paarl at the foot of the Hawequas Mountains. Demarcated under the Wine of Origin Scheme (Liquor Products Act 60 of 1989), warm days moderated by southeasterly breezes across alluvial and granite-derived soils support Chenin Blanc, Shiraz, Pinotage and Cabernet Sauvignon.',
            [],
            [ZA_SAWIS],
        ),
        'search': ['Wellington', 'Wellington WO', 'Wellington South Africa'],
    },
    'cl-pirque': {
        'year': None,
        'history': (
            'Pirque is an Andean-foothill wine area in the Alto Maipo corridor of Chile’s Valle del Maipo, positioned south of the Maipo River opposite Puente Alto. Listed under Chile’s wine zoning decree Decreto 464 de 1994 (consolidated text including Decreto 56 de 2018), stony alluvial terraces and cool mountain night winds support Cabernet Sauvignon, Carménère and Merlot.',
            [(2018, 'Current zoning text updated by Decreto 56 de 2018 amending Decreto 464 de 1994')],
            [CL_464],
        ),
        'search': ['Pirque', 'Pirque DO', 'Pirque Maipo'],
    },
    'cl-marchigue': {
        'year': None,
        'history': (
            'Marchigüe lies in the western, coastal-influenced side of Chile’s Valle de Colchagua in the Libertador General Bernardo O’Higgins Region. Listed under Chile’s wine zoning decree Decreto 464 de 1994 (consolidated text including Decreto 56 de 2018), Pacific afternoon breezes and clay-granite hills moderate warm summers for Syrah, Cabernet Sauvignon and Carménère.',
            [(2018, 'Current zoning text updated by Decreto 56 de 2018 amending Decreto 464 de 1994')],
            [CL_464],
        ),
        'search': ['Marchigüe', 'Marchigue', 'Marchigüe DO', 'Marchigue Colchagua'],
    },
    'cl-valle-del-huasco': {
        'year': None,
        'history': (
            'Valle del Huasco is a northern desert wine valley in Chile’s Región de Atacama, named in the original text of Decreto 464 de 1994. Arid sunny skies, calcareous alluvial terraces and cool Pacific coastal influence allow fresh, mineral-driven Sauvignon Blanc, Chardonnay, Syrah and Pinot Noir.',
            [(1994, 'Named in the original text of Decreto 464 de 1994 (Ministerio de Agricultura, Chile)')],
            [CL_464],
        ),
        'search': ['Valle del Huasco', 'Huasco DO', 'Huasco Atacama'],
    },
    'ar-los-chacayes': {
        'year': None,
        'history': (
            'Los Chacayes is a high-altitude Geographical Indication (IG) in the Tunuyán department of Mendoza’s Uco Valley, Argentina, sitting along the western alluvial fans of the Andes. Recognised by the Instituto Nacional de Vitivinicultura (INV) in 2017, stony calcareous-coated alluvial soils and wide diurnal swings produce structured Malbec, Cabernet Franc and Syrah.',
            [(2017, 'Recognised as an Argentine Geographical Indication (IG) by INV resolution')],
            [AR_INV],
        ),
        'search': ['Los Chacayes', 'Los Chacayes IG', 'Chacayes Uco Valley'],
    },
    'ar-san-rafael': {
        'year': None,
        'history': (
            'San Rafael is a southern Mendoza Geographical Indication (IG) in Argentina irrigated by the Diamante and Atuel rivers at the foot of the Andes. Recognised by the Instituto Nacional de Vitivinicultura (INV) in 2002, its sandy-loam plains and continental sunshine produce Malbec, Cabernet Sauvignon, Merlot, Bonarda and Chenin Blanc.',
            [(2002, 'Recognised as an Argentine Geographical Indication (IG) by INV resolution')],
            [AR_INV],
        ),
        'search': ['San Rafael IG', 'San Rafael Mendoza'],
    },
    'br-vale-do-sao-francisco': {
        'year': None,
        'history': (
            'Vale do São Francisco is a tropical semi-arid Indicação de Procedência (IP) straddling Pernambuco and Bahia in northeastern Brazil along the São Francisco River around Petrolina and Juazeiro. Registered by INPI on 1 November 2022 (BR402020000021-3), irrigated viticulture yields two harvests per year for sparkling wines, Syrah, Cabernet Sauvignon and Moscatel.',
            [(2022, 'Registered as Indicação de Procedência by INPI (BR402020000021-3, 1 November 2022)')],
            [BR_VSF],
        ),
        'search': ['Vale do São Francisco', 'Vale do Sao Francisco', 'Vale do São Francisco IP'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year'] is not None:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in SOUTH7.items():
        e = by['region', rid]
        if rid == 'ar-san-rafael':
            e['t'] = 'San Rafael IG'
            e['n'] = [k for k in e['n'] if k != 'san rafael']
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in SOUTH7.items():
        apply(rid, x)
    search_names()
    print(len(SOUTH7), 'regions')
