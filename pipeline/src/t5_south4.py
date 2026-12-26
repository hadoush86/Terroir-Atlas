"""Tier 5, fourth list, group 20 (26 Dec 2026): nine wine regions of South America.

Valle del Pedernal, Calingasta, San Rafael (D.O.C.), Neuquén, Chapadmalal (Argentina);
Valle del Cachapoal, Valle del Malleco, Secano Interior (Chile);
Altos de Pinto Bandeira (Brazil).

Run after t5_oceania4.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INV, Wines of Argentina, SAG, BCN Ley Chile, Wines of Chile, Enoturismo Chile and INPI sources
cited here were read on 26 December 2026.
"""
import json

import batch10_south as b10
import batch11_spain_italy as b11
import t5_south2 as t5s
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}
OWN = 'Summary, in our own words, of '
RULE = b10.RULE

WOA_SJ = S('https://api.winesofargentina.org/uploads/web/regiones/cuyo/san-juan/pdf/pdf-viejos/-PROVINCE-SAN-JUAN-ENG.pdf', 'Province of San Juan: region sheet', 'Wines of Argentina')
WOA_MZ24 = S('https://api.winesofargentina.org/uploads/web/regiones/cuyo/mendoza/pdf/PROVINCE-MENDOZA-ENG.pdf', 'Province of Mendoza: region sheet (INV 2024 data)', 'Wines of Argentina')
WOA_AR21 = S('https://api.winesofargentina.org/uploads/2021/07/F6odkpjYXf_WOFA_Argentine_Wine_Regions_2021.pdf', 'Argentine Wine Regions 2021', 'Wines of Argentina')
WOA_PAT = S('https://api.winesofargentina.org/uploads/web/regiones/patagonia-y-atlantica/pdf/bu/PATAGONIA-AND-ATLANTIC-REGION-ENG.pdf', 'Patagonia & Atlantic Region: region sheet', 'Wines of Argentina')
WOA_20 = S('https://api.winesofargentina.org/uploads/2020/05/DPjyqax9UM_RepCosecha2020_ENG.pdf', 'Harvest report 2020 — Argentina', 'Wines of Argentina')

INV_RES = S('https://www.argentina.gob.ar/inv/resoluciones-especificas-ig-y-doc', 'Resoluciones Específicas IG y DOC (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV)')
INV_SR = S('https://www.argentina.gob.ar/normativa/nacional/norma-137668/texto', 'Resolución C 31/2007 — D.O.C. San Rafael (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV)')
INV_CH = S('https://www.argentina.gob.ar/normativa/nacional/norma-232690/texto', 'Resolución 20/2014 — I.G. Chapadmalal (in Spanish)', 'Instituto Nacional de Vitivinicultura (INV)')

CL_DEC464 = S('https://www.sag.gob.cl/sites/default/files/decreto_ndeg_464.pdf', 'Decreto N° 464: Zonificación Vitícola y Denominación de Origen (in Spanish)', 'Servicio Agrícola y Ganadero (SAG)')
CL_DEC4 = S('https://www.bcn.cl/leychile/Navegar?idNorma=1225985&idVersion=2026-07-14', 'Decreto 4 (14 July 2026) — Modifica Decreto N° 464, Secano Interior (in Spanish)', 'Biblioteca del Congreso Nacional de Chile (BCN)')
CL_REG_ES = S('https://www.winesofchile.org/es/winegrowing-regions/', 'Winegrowing Regions (in Spanish)', 'Wines of Chile')
CL_CA = S('https://www.enoturismochile.cl/valles/valle-del-cachapoal/', 'Valle del Cachapoal (in Spanish)', 'Enoturismo Chile (national wine tourism programme)')
CL_MA = S('https://www.enoturismochile.cl/valles/valle-del-malleco/', 'Valle del Malleco (in Spanish)', 'Enoturismo Chile (national wine tourism programme)')

BR_INPI = S('https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/certificados-de-ig/certificado_br4120210000034_altos-de-pinto-bandeira.pdf', 'Certificado de Registro de Indicação Geográfica BR 412021000003-4 & Caderno de Especificações Técnicas — D.O. Altos de Pinto Bandeira (in Portuguese)', 'Instituto Nacional da Propriedade Industrial (INPI)')

CL_DATES = [(1994, 'Decreto 464 sets up Chile’s wine zones'), (2018, 'Decreto 56 updates the wine zoning text')]

SOUTH4 = {
    'ar-valle-del-pedernal': {
        'history': (
            'Part of San Juan’s late-20th-century move into cool, high-elevation Andean valleys, Valle del Pedernal was recognised as a Geographical Indication (I.G.) by INV Resolución C 21/07 in 2007.',
            [(2007, 'Valle del Pedernal is recognised as an Argentine Geographical Indication (I.G.) by INV Resolución C 21/07')],
            [WOA_SJ, INV_RES],
        ),
        'land': (
            OWN + 'the Wines of Argentina San Juan province sheet and 2020 harvest report.\n\n'
            'Located in southwest San Juan about 90 km from San Juan city, tucked between two precordillera ranges and sheltered by hills. Vineyards cover roughly 820 ha (2021 INV data) across varied hillside slopes and exposures at 1,250 to 1,500 m elevation in an arid, continental desert climate (about 150 mm annual rainfall, Winkler III).',
            [WOA_SJ, WOA_20],
        ),
        'rules': b10.AR_RULES('Valle del Pedernal'), 'law': [b10.INVL, INV_RES],
        'search': ['valle del pedernal', 'pedernal', 'pedernal valley'],
    },
    'ar-calingasta': {
        'history': (
            'Planted in the mid-20th century largely with Criolla grapes—Moscatel Blanco, Torrontés Sanjuanino and Listán Prieto—Calingasta shifted toward high-altitude red wines in the 21st century. Valle de Calingasta was registered as an I.G. by INV Resolución C 41/13 in 2013.',
            [(2013, 'Valle de Calingasta is registered as an Argentine Geographical Indication (I.G.) by INV Resolución C 41/13')],
            [WOA_SJ, INV_RES],
        ),
        'land': (
            OWN + 'the Wines of Argentina San Juan province sheet.\n\n'
            'A 100 km-long mountain valley in San Juan sitting between the Cordillera de los Andes to the west and the Precordillera to the east, with 207.9 ha of vineyards (2021 INV data) at 1,350 to 1,750 m elevation. It is extremely dry (50 to 100 mm annual rainfall) with around 350 sunny days a year, a 23 °C average diurnal range, and mainly alluvial soils with colluvial pockets.',
            [WOA_SJ],
        ),
        'rules': b10.AR_RULES('Valle de Calingasta'), 'law': [b10.INVL, INV_RES],
        'search': ['calingasta', 'valle de calingasta', 'calingasta valley'],
    },
    'ar-san-rafael-doc': {
        'history': (
            'San Rafael is one of only two Controlled Designations of Origin (D.O.C.) in Argentina alongside Luján de Cuyo. Its D.O.C. status was formally recognised and registered by INV Resolución C 31/2007 on 27 November 2007 (published 14 February 2008); Wines of Argentina notes that only Luján de Cuyo D.O.C. is actively used today.',
            [(2007, 'San Rafael D.O.C. is recognised and registered by INV Resolución C 31/2007'), (2008, 'Resolución C 31/2007 is published in the Boletín Oficial')],
            [INV_SR, WOA_AR21, WOA_MZ24],
        ),
        'land': (
            OWN + 'INV Resolución C 31/2007 and the Wines of Argentina Mendoza province sheet.\n\n'
            'Located in Mendoza’s South Oasis with an annual average temperature of 14.5 to 15.5 °C. The delimited D.O.C. area sits around 692 m elevation and encompasses parts of the San Rafael districts of Cañada Seca, Cuadro Benegas, Cuadro Nacional, El Cerrito, Goudge, Jaime Prats, La Llave, Las Paredes, Rama Caída, Real del Padre, Villa Atuel and Ciudad.',
            [INV_SR, WOA_MZ24],
        ),
        'rules': [
            RULE('“D.O.C. San Rafael” on the label', 'Wines must be made inside registered D.O.C. San Rafael wineries from grapes grown in registered vineyards within the delimited San Rafael production area (INV Resolución C 31/2007, Ley 25.163).'),
            *b10.AR_RULES('San Rafael')[1:],
        ],
        'law': [b10.INVL, INV_SR],
        'search': ['san rafael', 'san rafael doc', 'doc san rafael'],
    },
    'ar-neuquen': {
        'history': (
            'Following Argentina’s 1990s vineyard deregulation, a modern Patagonian wine hub was launched in 1999 in San Patricio del Chañar to diversify Neuquén’s economy. Neuquén is one of the two main Geographical Indications within Patagonia (recognised from 2002 alongside Río Negro).',
            [(1999, 'Modern viticultural hub established in San Patricio del Chañar, Neuquén'), (2002, 'Patagonia G.I. framework approved, led by Neuquén and Río Negro')],
            [WOA_PAT, WOA_20],
        ),
        'land': (
            OWN + 'the Wines of Argentina Patagonia & Atlantic sheet and 2020 harvest report.\n\n'
            'Situated in northern Patagonia northwest of Río Negro, with 1,762 ha of vineyards centred around San Patricio del Chañar. The cool, dry continental climate combines abundant southern-latitude sunlight with constant westerly winds that keep vines healthy and thicken grape skins on stony, sandy and calcareous river-valley soils.',
            [WOA_PAT, WOA_20],
        ),
        'rules': b10.AR_RULES('Neuquén'), 'law': [b10.INVL, t5s.INV_IG],
        'search': ['neuquen', 'neuquén', 'san patricio del chanar', 'san patricio del chañar'],
    },
    'ar-chapadmalal': {
        'history': (
            'Argentina’s easternmost wine region developed in 2007 as a pioneering coastal vineyard venture near the Atlantic Ocean in Buenos Aires province. Chapadmalal was formally recognised as an Argentine Geographical Indication (I.G.) by INV Resolución 20/2014 on 17 July 2014.',
            [(2007, 'Modern oceanic vineyard development begins in Chapadmalal'), (2014, 'I.G. Chapadmalal is recognised by INV Resolución 20/2014')],
            [WOA_PAT, INV_CH],
        ),
        'land': (
            OWN + 'the Wines of Argentina Patagonia & Atlantic sheet and INV Resolución 20/2014.\n\n'
            'Located on the Atlantic edge of Buenos Aires province (which totals 98.1 ha of wine vineyards in 2020 INV data), Chapadmalal is Argentina’s easternmost G.I. Direct oceanic influence creates a cool maritime climate focused on crisp white wines, sparkling wines and Pinot Noir.',
            [WOA_PAT, INV_CH],
        ),
        'rules': b10.AR_RULES('Chapadmalal'), 'law': [b10.INVL, INV_CH],
        'search': ['chapadmalal', 'ig chapadmalal', 'chapadmalal buenos aires'],
    },
    'cl-valle-del-cachapoal': {
        'history': (
            'The northern half of the Rapel Valley in Chile’s Central Valley, Valle del Cachapoal preserves old vineyards over a century old alongside modern Andean-foothill estates. Its legal boundaries and six areas were established under Decreto 464.',
            CL_DATES,
            [CL_DEC464, CL_CA, b10.CLBCN],
        ),
        'land': (
            OWN + 'Decreto 464, Wines of Chile and Enoturismo Chile.\n\n'
            'Defined as Cachapoal Province (O’Higgins Region), encompassing six official areas: Rancagua, Requínoa, Rengo, Peumo, Machalí and Coltauco. Conditions span from cool Andean foothills in Alto Cachapoal (vineyards above 1,000 m in Coya) to warm temperate slopes near Lake Rapel and clay soils with gentle Pacific breezes in Peumo.',
            [CL_DEC464, CL_REG_ES, CL_CA],
        ),
        'rules': b10.CL_RULES('Valle del Cachapoal'), 'law': [b10.CLLAW, CL_DEC464],
        'search': ['cachapoal', 'valle del cachapoal', 'cachapoal valley', 'alto cachapoal'],
    },
    'cl-valle-del-malleco': {
        'history': (
            'Chile’s smallest and southernmost subregion in the Región Vitícola del Sur, Valle del Malleco lies in La Araucanía and has attracted cool-climate viticulture and dry-farmed plantings for Chardonnay and Pinot Noir. Its boundaries are defined by Decreto 464.',
            CL_DATES,
            [CL_DEC464, CL_REG_ES, CL_MA],
        ),
        'land': (
            OWN + 'Decreto 464, Wines of Chile and Enoturismo Chile.\n\n'
            'Located in Malleco Province (La Araucanía) between the Andes and the Nahuelbuta coastal range, extending toward 40° S. The legal subregion covers Angol, Collipulli, Ercilla, Los Sauces, Lumaco, Purén, Renaico, Traiguén and Victoria, with Traiguén as its named area, in a cool, humid climate with dry-farmed vineyards.',
            [CL_DEC464, CL_REG_ES, CL_MA],
        ),
        'rules': b10.CL_RULES('Valle del Malleco'), 'law': [b10.CLLAW, CL_DEC464],
        'search': ['malleco', 'valle del malleco', 'malleco valley', 'traiguen'],
    },
    'cl-secano-interior': {
        'history': (
            'Created as a Special Designation of Origin (Denominación de Origen Especial) under Article 3 bis of Decreto 464 to recognise Chile’s historic rain-fed (secano) bush-vine vineyards of País and Cinsault. On 14 July 2026, Decreto 4 expanded the eligible territory to seven additional communes in the Biobío Region.',
            [(1994, 'Decreto 464 establishes Chile’s wine zoning framework'), (2006, 'Secano Interior special denomination added to Decreto 464'), (2026, 'Decreto 4 (14 July 2026) adds seven Biobío communes to Secano Interior')],
            [CL_DEC464, CL_DEC4],
        ),
        'land': (
            OWN + 'Decreto 464 (Article 3 bis) as amended by Decreto 4 (14 July 2026).\n\n'
            'A cross-regional rain-fed (unirrigated) interior zone spanning dry-farmed areas across Curicó, Maule, Itata/Ñuble and Biobío—including Cauquenes, San Javier, Pencahue, Portezuelo, Coelemu, Quirihue, Ránquil, Yumbel and, since July 2026, Hualqui, Nacimiento, Los Ángeles, Laja, San Rosendo, Santa Juana and Tomé.',
            [CL_DEC464, CL_DEC4],
        ),
        'rules': [
            RULE('“Secano Interior” on the label', 'Special Designation of Origin (Article 3 bis, Decreto 464 as amended by Decreto 4 of 14 July 2026) reserved exclusively for wines made from País or Cinsault grown in the defined rain-fed (secano) areas.'),
            *b10.CL_RULES('Secano Interior')[1:],
        ],
        'law': [b10.CLLAW, CL_DEC464, CL_DEC4],
        'search': ['secano interior', 'do secano interior'],
    },
    'br-altos-de-pinto-bandeira': {
        'history': (
            'Granted by Brazil’s INPI on 29 November 2022 (registration BR 412021000003-4, filed by Asprovinho on 12 April 2021), Altos de Pinto Bandeira is a Denominação de Origem dedicated exclusively to traditional-method natural sparkling wine (*espumante natural*).',
            [(2021, 'Asprovinho files D.O. Altos de Pinto Bandeira application with INPI'), (2022, 'INPI grants D.O. Altos de Pinto Bandeira (BR 412021000003-4) on 29 November 2022')],
            [BR_INPI],
        ),
        'land': (
            OWN + 'INPI Certificate BR 412021000003-4 and its Caderno de Especificações Técnicas.\n\n'
            'A continuous 65 km² highland plateau in Rio Grande do Sul’s Serra Gaúcha on the left bank of the Rio das Antas valley, spanning Pinto Bandeira (76.6%), Farroupilha (19.0%) and Bento Gonçalves (4.4%) at 520 to 770 m altitude. Soils are derived from Caxias-facies basalt (Argissolos Bruno-Acinzentados and Cambissolos Háplicos) in a mild highland mesoclimate with good air circulation.',
            [BR_INPI],
        ),
        'rules': [
            RULE('Product & method', 'Exclusively natural sparkling wine (espumante natural) fermented in bottle by the Traditional Method inside the delimited D.O. area (INPI BR 412021000003-4).'),
            RULE('Origin & varieties', '100% grapes grown in the delimited 65 km² area from Vitis vinifera Chardonnay, Pinot Noir and Riesling Itálico (Riesling Itálico capped at 25% of final volume).'),
            RULE('Viticulture & pressing', 'Vertical trellising (espaldeira or Ypsilon), manual harvest (mechanical harvesting prohibited) and whole-cluster (non-destemmed) pressing.'),
        ],
        'law': [BR_INPI],
        'search': ['altos de pinto bandeira', 'do altos de pinto bandeira', 'pinto bandeira do'],
        'rules_note': 'The D.O. Altos de Pinto Bandeira Technical Specification fixes the boundary, permitted varieties, vertical trellising, manual harvest, whole-cluster pressing and exclusive Traditional Method production.',
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    d.setdefault('official_texts', {})['link'] = {'text': x['land'][0], 'lang': 'en', 'machine_translated': False, 'sources': x['land'][1]}
    d['styles'] = {
        **(d.get('styles') or {}),
        'rules': {'ageing': x['rules'], 'note': x.get('rules_note', 'The geographical indication fixes the boundary and label rules, not a grape list, yield or ageing time.')},
        'sources': x['law'],
    }
    d['completeness']['missing'] = ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in SOUTH4.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in SOUTH4.items():
        apply(rid, x)
    search_names()
    print(len(SOUTH4), 'regions')
