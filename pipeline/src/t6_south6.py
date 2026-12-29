"""Tier 6, sixth list, group 35 (27 Dec 2026): nine Southern Hemisphere GI/WO/DO/IG/IP appellations (563 curated total — Sixth List complete).

Australia (2): Gippsland (VIC), Granite Belt (QLD).
New Zealand (1): Bannockburn (Central Otago).
South Africa (2): Cape Point WO, Ceres Plateau WO.
Chile (2): Peumo (Cachapoal, Entre Cordilleras), Valle de Osorno (Región Austral).
Argentina (1): Cachi IG (Salta).
Brazil (1): Vinhos de Altitude de Santa Catarina IP.

Run after t6_na6.py, before build_curated.py. Safe to run again: every value is set, not appended.
All Wine Australia, IPONZ, SAWIS, UK GI register, BCN LeyChile (Decreto 464), INV Argentina and INPI Brazil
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
NZ_BAN = S(
    'https://www.iponz.govt.nz/get-ip/geographical-indications/register/bannockburn/',
    'New Zealand Geographical Indications Register: Bannockburn (IPONZ IP 1028)',
    'Intellectual Property Office of New Zealand (IPONZ)'
)
ZA_SAWIS = S(
    'https://www.sawis.co.za/cert/download/Production_areas.pdf',
    'Production Areas Defined in Terms of the Wine of Origin Scheme (Liquor Products Act 60 of 1989)',
    'South African Wine Industry Information & Systems (SAWIS)'
)
UK_CP = S(
    'https://www.gov.uk/protected-food-drink-names/cape-point',
    'Cape Point: UK protected wine geographical indication',
    'Department for Environment, Food & Rural Affairs (UK GI register)'
)
CL_464 = S(
    'https://www.bcn.cl/leychile/navegar?idNorma=13601',
    'Decreto 464 de 1994 (Ministerio de Agricultura): Zonificación Vitícola de Chile (consolidated text, in Spanish)',
    'Biblioteca del Congreso Nacional de Chile (LeyChile)'
)
AR_INV = S(
    'https://www.argentina.gob.ar/sites/default/files/2022/04/i.g._y_d.o.c._de_la_republica_argentina.pdf',
    'Indicaciones Geográficas y Denominaciones de Origen de la República Argentina: Cachi (INV Res. C.32/2002)',
    'Instituto Nacional de Vitivinicultura (INV), Argentina'
)
BR_SC = S(
    'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/SantaCatarina.pdf',
    'INPI Technical Sheet: Indicação de Procedência Vinhos de Altitude de Santa Catarina (BR402020000008-6)',
    'Instituto Nacional da Propriedade Industrial (INPI), Brazil'
)

SOUTH6 = {
    'au-gippsland': {
        'year': None,
        'history': (
            'Gippsland is a sprawling cool-maritime Australian Geographical Indication Zone across south-eastern Victoria from Bass Strait and Phillip Island to the Victorian Alps. Entered on the Wine Australia Register of Protected GIs on 1 May 1996, its rolling green hills and cool southerly breezes produce taut, savoury Pinot Noir and Chardonnay alongside crisp sparkling wines.',
            [(1996, 'Entered on the Wine Australia Register of Protected GIs as a Zone (1 May 1996)')],
            [AU_GI, AU_BLEND],
        ),
        'search': ['Gippsland', 'Gippsland GI', 'Gippsland Victoria'],
    },
    'au-granite-belt': {
        'year': None,
        'history': (
            'Granite Belt is Queensland’s premier high-elevation wine region, centred around Stanthorpe and Ballandean on the Great Dividing Range at 700–1,000 m altitude near the New South Wales border. Entered on the Wine Australia Register of Protected GIs on 25 March 2002, its decomposed granite soils and crisp winter nights support Shiraz, Cabernet Sauvignon and a wide range of Mediterranean alternative varieties.',
            [(2002, 'Entered on the Wine Australia Register of Protected GIs as a Region (25 March 2002)')],
            [AU_GI, AU_BLEND],
        ),
        'search': ['Granite Belt', 'Granite Belt GI', 'Granite Belt Queensland', 'Stanthorpe wine'],
    },
    'nz-bannockburn': {
        'year': None,
        'history': (
            'Bannockburn occupies a warm, dry north-facing crescent of ancient gold-mining terraces and schist-derived soils at 220–370 m elevation on the southern side of the Kawarau River inside New Zealand’s Central Otago GI. Registered as a separate New Zealand Geographical Indication in 2022 (IPONZ IP 1028), it is Central Otago’s most intensively planted sub-region for Pinot Noir, Chardonnay, Riesling and Pinot Gris.',
            [(2022, 'Registered as a New Zealand Geographical Indication (IPONZ IP 1028, published February 2022)')],
            [NZ_BAN],
        ),
        'search': ['Bannockburn', 'Bannockburn GI', 'Bannockburn Central Otago'],
    },
    'za-cape-point': {
        'year': None,
        'history': (
            'Cape Point covers the narrow maritime strip along the Cape Peninsula south of Cape Town between the cold Benguela current of the Atlantic Ocean and False Bay. Protected under South Africa’s Wine of Origin framework and on the UK Geographical Indications register (31 December 2020), its cool ocean-swept sandstone slopes focus on taut Sauvignon Blanc and Sémillon.',
            [(2020, 'Protected on the UK Geographical Indications register (31 December 2020)')],
            [ZA_SAWIS, UK_CP],
        ),
        'search': ['Cape Point', 'Kaappunt', 'Cape Point WO', 'Cape Point South Africa'],
    },
    'za-ceres-plateau': {
        'year': None,
        'history': (
            'Ceres Plateau (Ceres Plato) is a high-altitude, snow-dusted Wine of Origin district in the Western Cape’s Warm Bokkeveld basin above 900 m elevation, encircled by the Skurweberg and Hex River mountains. Defined under South Africa’s Wine of Origin Scheme (Liquor Products Act 60 of 1989) and protected in the UK (2020), its cold winters and cool nights yield high-acid Chardonnay, Pinot Noir and Syrah.',
            [(2020, 'Protected on the UK Geographical Indications register (31 December 2020)')],
            [ZA_SAWIS],
        ),
        'search': ['Ceres Plateau', 'Ceres Plato', 'Ceres Plateau WO', 'Ceres South Africa'],
    },
    'cl-peumo': {
        'year': (1994, 'Zoning system established by Decreto 464 de 1994; Área Peumo legal limits updated by Decreto 56 de 2018 (Peumo, Pichidegua, Las Cabras, San Vicente)', CL_464),
        'history': (
            'Peumo is a Chilean Área in Valle del Cachapoal (Región Vitícola del Valle Central) spanning Peumo, Pichidegua, Las Cabras and San Vicente along the Cachapoal River, carrying the "Entre Cordilleras" label term under Decreto 464. Its deep clay terraces warmed by sunny afternoons and cooled by river breezes make it Chile’s benchmark origin for Carménère.',
            [(1994, 'Chilean viticultural zoning system established under Decreto 464 de 1994'),
             (2018, 'Decreto 56 de 2018 set the current four-commune boundary and Entre Cordilleras eligibility for Área Peumo')],
            [CL_464],
        ),
        'search': ['Peumo', 'Peumo Cachapoal', 'Peumo Chile', 'Peumo Carménère'],
    },
    'cl-valle-de-osorno': {
        'year': (1994, 'Zoning system established by Decreto 464 de 1994; Subregión Valle de Osorno boundaries updated by Decreto 27 de 2025 (Osorno, San Pablo, Purranque, La Unión, Futrono)', CL_464),
        'history': (
            'Valle de Osorno is one of Chile’s southernmost viticultural Subregiones in the Región Austral (Los Lagos and Los Ríos), spanning Osorno, San Pablo, Purranque, La Unión and Futrono at ~40–41° S. Defined under Decreto 464 (updated by Decreto 27 of 2025), its cool, rainy volcanic-ash slopes specialise in crisp Pinot Noir, Chardonnay, Sauvignon Blanc, Riesling and sparkling wines.',
            [(1994, 'Chilean viticultural zoning system established under Decreto 464 de 1994'),
             (2025, 'Decreto 27 de 2025 updated the five-commune limits of Subregión Valle de Osorno')],
            [CL_464],
        ),
        'search': ['Valle de Osorno', 'Osorno Valley', 'Osorno Chile'],
    },
    'ar-cachi': {
        'year': None,
        'history': (
            'Cachi sits at extreme Andean altitudes (2,200–3,000+ m) in the northern Calchaquí Valleys of Salta province, north-western Argentina, where intense ultraviolet sunlight and freezing mountain nights create thick-skinned, aromatic fruit. Recognised as an Argentine Indicación Geográfica by INV Resolution C.32/2002, it produces structured high-altitude Malbec, Cabernet Sauvignon, Merlot and Torrontés.',
            [(2002, 'Recognised as an Argentine Indicación Geográfica by INV Resolution C.32/2002')],
            [AR_INV],
        ),
        'search': ['Cachi', 'Cachi Salta', 'Cachi IG', 'Cachi Argentina'],
    },
    'br-santa-catarina': {
        'year': None,
        'history': (
            'Vinhos de Altitude de Santa Catarina is a Brazilian Indicação de Procedência (INPI BR402020000008-6, granted 29 June 2021) covering high-altitude vineyards (900–1,400 m) across the Planalto Serrano and Planalto Norte of Santa Catarina state in southern Brazil, centred on São Joaquim. Its cool mountain climate produces crisp Sauvignon Blanc, Chardonnay, Pinot Noir, Cabernet Sauvignon and traditional-method sparkling wines.',
            [(2021, 'Registered as Brazilian Indicação de Procedência Vinhos de Altitude de Santa Catarina (INPI BR402020000008-6, 29 June 2021)')],
            [BR_SC],
        ),
        'search': ['Vinhos de Altitude de Santa Catarina', 'Santa Catarina', 'São Joaquim wine', 'Santa Catarina IP'],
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
    for rid, x in SOUTH6.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in SOUTH6.items():
        apply(rid, x)
    search_names()
    print(len(SOUTH6), 'regions')
