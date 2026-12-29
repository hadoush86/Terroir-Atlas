"""Tier 7, seventh list, group 38 (27 Dec 2026): eighteen Iberia & Atlantic/Northern Europe appellations (617 curated total).

Spain (10): Valencia, Cataluña, Tarragona, Valdepeñas, Ribera del Guadiana, Granada, León, Méntrida, Arlanza, Uclés.
Portugal (4): Madeirense, Encostas d’Aire, Lagoa, Torres Vedras.
Belgium (1): Hagelandse wijn. Netherlands (1): Achterhoek - Winterswijk.
United Kingdom (1): The Crouch Valley. Denmark (1): Røsnæs.

Run after t7_italy7.py, before build_curated.py. Safe to run again: every value is set, not appended.
All official registers cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
import doc_only
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)
MAPA_ES = lambda name: S(
    'https://www.mapa.gob.es/es/alimentacion/temas/calidad-diferenciada/dop-igp/default.aspx',
    f'DOP {name} — Calidad Diferenciada (MAPA, in Spanish)',
    'Ministerio de Agricultura, Pesca y Alimentación (MAPA), Spain'
)
IVV_PT = lambda name: S(
    'https://www.ivv.gov.pt/np4/home.html',
    f'DOP {name} — Regiões Vitivinícolas (IVV, in Portuguese)',
    'Instituto da Vinha e do Vinho (IVV), Portugal'
)
DR_PT = lambda url, title: S(
    url,
    title,
    'Diário da República, Portugal'
)
UK_GI = S(
    'https://www.gov.uk/protected-food-drink-names',
    'UK Geographical Indications register — The Crouch Valley (applied)',
    'UK Department for Environment, Food and Rural Affairs (DEFRA)'
)

EU_VAL = EAMB('PDO-ES-A0872', 'Valencia')
ES_VAL = MAPA_ES('Valencia')

EU_CAT = EAMB('PDO-ES-A1549', 'Cataluña')
ES_CAT = MAPA_ES('Cataluña')

EU_TAR = EAMB('PDO-ES-A1555', 'Tarragona')
ES_TAR = MAPA_ES('Tarragona')

EU_VDP = EAMB('PDO-ES-A0051', 'Valdepeñas')
ES_VDP = MAPA_ES('Valdepeñas')

EU_RDG = EAMB('PDO-ES-A1295', 'Ribera del Guadiana')
ES_RDG = MAPA_ES('Ribera del Guadiana')

EU_GRA = EAMB('PDO-ES-A1475', 'Granada')
ES_GRA = MAPA_ES('Granada')

EU_LEO = EAMB('PDO-ES-A0882', 'León')
ES_LEO = MAPA_ES('León')

EU_MEN = EAMB('PDO-ES-A0047', 'Méntrida')
ES_MEN = MAPA_ES('Méntrida')

EU_ARL = EAMB('PDO-ES-A0613', 'Arlanza')
ES_ARL = MAPA_ES('Arlanza')

EU_UCL = EAMB('PDO-ES-A0050', 'Uclés')
ES_UCL = MAPA_ES('Uclés')

EU_MAD = EAMB('PDO-PT-A0039', 'Madeirense')
PT_MAD = IVV_PT('Madeirense')

EU_EDA = EAMB('PDO-PT-A1470', 'Encostas d’Aire')
PT_EDA = IVV_PT('Encostas d’Aire')

EU_LAG = EAMB('PDO-PT-A1450', 'Lagoa')
PT_LAG = DR_PT('https://www.ivv.gov.pt/wp-content/uploads/2026/01/Anuario_IVV_2023.pdf', 'Anuário IVV 2023: Decreto-Lei n.º 299/90 (Lagoa, Lagos, Portimão e Tavira)')

EU_TVE = EAMB('PDO-PT-A1465', 'Torres Vedras')
PT_TVE = DR_PT('https://www.ivv.gov.pt/wp-content/uploads/2026/01/Anuario_IVV_2023.pdf', 'Anuário IVV 2023: Decreto-Lei n.º 296/90 (Alenquer, Arruda e Torres Vedras)')

EU_HAG = EAMB('PDO-BE-A1499', 'Hagelandse wijn')
EU_AWI = EAMB('PDO-NL-02402', 'Achterhoek - Winterswijk')
EU_ROS = EAMB('PDO-DK-03048', 'Røsnæs')

IBERIA_EU7 = {
    'es-valencia': {
        'year': None,
        'history': (
            'DO Valencia covers four Mediterranean subzones across the province of Valencia—Valentino, Alto Turia, Clariano and Moscatel de Valencia—spanning from coastal plains to inland limestone uplands. Protected in the EU register since 1986 (PDO-ES-A0872), it produces fresh whites, aromatic Moscatel, bright rosés, fruit-forward Monastrell and Bobal reds and traditional liqueur wines.',
            [(1986, 'EU Protected Designation of Origin protection recorded (PDO-ES-A0872)')],
            [EU_VAL, ES_VAL],
        ),
        'search': ['Valencia', 'DO Valencia', 'Valencia DOP'],
    },
    'es-cataluna': {
        'year': None,
        'history': (
            'DO Cataluña (Catalunya) is Catalonia’s region-wide umbrella appellation, created to allow growers across Catalonia’s diverse coastal and inland zones to blend or bottle varietal wines from both local and international grapes. Protected in the EU register (PDO-ES-A1549), it spans dry whites, rosés, modern reds and sparkling styles.',
            [(2004, 'EU Protected Designation of Origin protection recorded (PDO-ES-A1549)')],
            [EU_CAT, ES_CAT],
        ),
        'search': ['Cataluna', 'Cataluña', 'Catalunya DO', 'DO Cataluna'],
    },
    'es-tarragona': {
        'year': None,
        'history': (
            'DO Tarragona spans the Mediterranean coastal hills of Camp de Tarragona and the inland Ebro valley of Ribera d’Ebre in southern Catalonia. Protected in the EU register since 1986 (PDO-ES-A1555), it blends light, crisp dry whites and reds with historic amber liqueur wines such as Mistela, Garnacha and Tarragona Clásico.',
            [(1986, 'EU Protected Designation of Origin protection recorded (PDO-ES-A1555)')],
            [EU_TAR, ES_TAR],
        ),
        'search': ['Tarragona', 'DO Tarragona', 'Tarragona Clásico'],
    },
    'es-valdepenas': {
        'year': (1932, 'Valdepeñas recognised as a Spanish DO in 1932 (one of Spain’s original wine designations; EU PDO-ES-A0051)', ES_VDP),
        'history': (
            'DO Valdepeñas sits on the southern Meseta of Ciudad Real in Castilla-La Mancha, where lime-rich limestone soils and extreme continental summers ripen Cencibel (Tempranillo) and Airén. One of Spain’s original designations of origin (1932), it produces light dry Airén whites alongside traditional young and barrel-aged Tempranillo reds.',
            [(1932, 'Valdepeñas recognised as a Spanish Denominación de Origen'),
             (1986, 'EU Protected Designation of Origin protection recorded (PDO-ES-A0051)')],
            [ES_VDP, EU_VDP],
        ),
        'search': ['Valdepenas', 'Valdepeñas', 'DO Valdepenas'],
    },
    'es-ribera-del-guadiana': {
        'year': None,
        'history': (
            'DO Ribera del Guadiana is Extremadura’s flagship wine appellation, uniting six subzones across Badajoz and Cáceres—including Tierra de Barros, Cañamero and Matanegra. Protected in the EU register (PDO-ES-A1295), it showcases crisp Cayetana Blanca, Pardina and Alarije whites alongside balanced Tempranillo and Garnacha reds.',
            [(2004, 'EU Protected Designation of Origin protection recorded (PDO-ES-A1295)')],
            [EU_RDG, ES_RDG],
        ),
        'search': ['Ribera del Guadiana', 'DO Ribera del Guadiana', 'Extremadura wine'],
    },
    'es-granada': {
        'year': None,
        'history': (
            'DO Granada encompasses high-altitude vineyards across Granada province in Andalusia—ranging from the northern plateaus of the Altiplano to the steep southern slopes of the Sierra Nevada and Contraviesa-Alpujarra. Protected in the EU register (PDO-ES-A1475), its wide diurnal swings preserve freshness in dry whites, rosés and structured mountain reds.',
            [(2009, 'EU Protected Designation of Origin protection recorded (PDO-ES-A1475)')],
            [EU_GRA, ES_GRA],
        ),
        'search': ['Granada', 'DO Granada', 'Contraviesa Alpujarra'],
    },
    'es-leon': {
        'year': None,
        'history': (
            'DO León (formerly Tierra de León) occupies alluvial gravel plains and river terraces in southern León and northern Valladolid provinces of Castilla y León. Protected in the EU register (PDO-ES-A0882), it is defined by two indigenous varieties: crisp, floral Albarín Blanco and intensely aromatic, high-acid Prieto Picudo.',
            [(2004, 'EU Protected Designation of Origin protection recorded (PDO-ES-A0882)')],
            [EU_LEO, ES_LEO],
        ),
        'search': ['Leon', 'León', 'DO Leon', 'Tierra de Leon', 'Prieto Picudo'],
    },
    'es-mentrida': {
        'year': None,
        'history': (
            'DO Méntrida lies in north-western Toledo province in Castilla-La Mancha, stretching along the sandy granite foothills of the Sierra de Gredos west of Madrid. Protected in the EU register since 1986 (PDO-ES-A0047), it centres on old-vine Garnacha Tinta producing aromatic, mineral-edged reds alongside dry Albillo Real whites.',
            [(1986, 'EU Protected Designation of Origin protection recorded (PDO-ES-A0047)')],
            [EU_MEN, ES_MEN],
        ),
        'search': ['Mentrida', 'Méntrida', 'DO Mentrida'],
    },
    'es-arlanza': {
        'year': None,
        'history': (
            'DO Arlanza follows the high-altitude Arlanza river valley across Burgos and Palencia provinces in Castilla y León, north of Ribera del Duero. Protected in the EU register (PDO-ES-A0613), its cool continental elevation yields structured, wild-fruit Tinta del País (Tempranillo) reds alongside fresh rosés and Albillo whites.',
            [(2006, 'EU Protected Designation of Origin protection recorded (PDO-ES-A0613)')],
            [EU_ARL, ES_ARL],
        ),
        'search': ['Arlanza', 'DO Arlanza', 'Burgos Palencia wine'],
    },
    'es-ucles': {
        'year': None,
        'history': (
            'DO Uclés occupies high limestone hills around the historic town of Uclés across western Cuenca and eastern Toledo in Castilla-La Mancha. Protected in the EU register (PDO-ES-A0050), it focuses on structured Tempranillo-led reds, pale fruity young whites and vibrant rosés.',
            [(2007, 'EU Protected Designation of Origin protection recorded (PDO-ES-A0050)')],
            [EU_UCL, ES_UCL],
        ),
        'search': ['Ucles', 'Uclés', 'DO Ucles'],
    },
    'pt-madeirense': {
        'year': None,
        'history': (
            'DOP Madeirense governs the unfortified still table wines of the islands of Madeira and Porto Santo in the Atlantic, complementing the island’s historic fortified Madeira DOC. Protected in the EU register (PDO-PT-A0039), its volcanic-basalt slopes produce high-acid, mineral whites, crisp rosés and fresh Atlantic reds.',
            [(2007, 'EU Protected Designation of Origin protection recorded (PDO-PT-A0039)')],
            [EU_MAD, PT_MAD],
        ),
        'search': ['Madeirense', 'DOP Madeirense', 'Madeira table wine'],
    },
    'pt-encostas-d-aire': {
        'year': None,
        'history': (
            'DOP Encostas d’Aire spans the northern interior hills of the Lisboa wine region around Alcobaça and Ourém, sheltered from Atlantic storms by the Serra de Aire limestone ridge. Protected in the EU register (PDO-PT-A1470), it makes light, citrine dry whites and fresh, approachable reds from indigenous Portuguese varieties.',
            [(1991, 'EU Protected Designation of Origin protection recorded (PDO-PT-A1470)')],
            [EU_EDA, PT_EDA],
        ),
        'search': ['Encostas d Aire', 'Encostas d’Aire', 'DOC Encostas d Aire'],
    },
    'pt-lagoa': {
        'year': (1990, 'Recognised as DOC Lagoa by Decreto-Lei n.º 299/90 of 24 September 1990 (IVV Anuário)', PT_LAG),
        'history': (
            'DOP Lagoa is one of the four historic Algarve coastal denominations (alongside Lagos, Portimão and Tavira), situated on warm limestone and clay-sand terraces facing the southern Atlantic. Regulated under Decreto-Lei n.º 299/90, it yields smooth, fruity dry whites and medium-to-full-bodied Castelão and Negra Mole reds.',
            [(1990, 'Recognised by Decreto-Lei n.º 299/90 of 24 September 1990'),
             (1991, 'EU Protected Designation of Origin protection recorded (PDO-PT-A1450)')],
            [PT_LAG, EU_LAG],
        ),
        'search': ['Lagoa', 'DOC Lagoa', 'Algarve Lagoa'],
    },
    'pt-torres-vedras': {
        'year': (1990, 'Recognised by Decreto-Lei n.º 296/90 of 22 September 1990 (IVV Anuário)', PT_TVE),
        'history': (
            'DOP Torres Vedras sits in the Atlantic-cooled hills of the Lisboa wine region north-west of the Portuguese capital, where ocean breezes temper summer heat. Regulated under Decreto-Lei n.º 296/90, it produces fresh, aromatic Arinto-led dry whites and structured Castelão and Touriga Nacional reds.',
            [(1990, 'Recognised by Decreto-Lei n.º 296/90 of 22 September 1990'),
             (1996, 'EU Protected Designation of Origin protection recorded (PDO-PT-A1465)')],
            [PT_TVE, EU_TVE],
        ),
        'search': ['Torres Vedras', 'DOC Torres Vedras', 'Lisboa Torres Vedras'],
    },
    'be-hagelandse-wijn': {
        'year': (1997, 'Recognised in 1997 as Belgium’s first PDO (BOB) wine appellation (EU PDO-BE-A1499)', EU_HAG),
        'history': (
            'Hagelandse wijn spans the iron-sandstone hills of the Hageland east of Leuven in Flemish Brabant, Belgium. Recognised in 1997 as Belgium’s first Protected Designation of Origin wine appellation (PDO-BE-A1499), it focuses on crisp, mineral cool-climate whites—led by Chardonnay, Pinot varieties and Müller-Thurgau—alongside light reds.',
            [(1997, 'Hagelandse wijn recognised as Belgium’s first PDO wine appellation'),
             (2004, 'EU Protected Designation of Origin protection recorded (PDO-BE-A1499)')],
            [EU_HAG],
        ),
        'search': ['Hagelandse wijn', 'Hageland wine', 'Belgium Hageland PDO'],
    },
    'nl-achterhoek-winterswijk': {
        'year': (2020, 'Registered as an EU PDO (BOB) in July 2020 (PDO-NL-02402)', EU_AWI),
        'history': (
            'Achterhoek - Winterswijk is a Dutch Protected Designation of Origin in eastern Gelderland near the German border, planted on loamy, calcareous glacial soils around Winterswijk. Registered in 2020 (PDO-NL-02402), it specialises in cool-climate fungus-resistant PIWI varieties such as Johanniter, Solaris, Souvignier Gris, Regent and Pinotin.',
            [(2020, 'Achterhoek - Winterswijk registered as EU PDO (20 July 2020, PDO-NL-02402)')],
            [EU_AWI],
        ),
        'search': ['Achterhoek - Winterswijk', 'Achterhoek Winterswijk', 'Winterswijk wine'],
    },
    'gb-the-crouch-valley': {
        'year': None,
        'history': (
            'The Crouch Valley is a warm, dry river-estuary viticultural district in south-eastern Essex, England, lying on London Clay slopes along the River Crouch. An application for UK Protected Designation of Origin status (UK GI register) is pending, reflecting the valley’s focus on ripe still Chardonnay, Pinot Noir and Bacchus alongside English sparkling wine.',
            [(2025, 'UK GI PDO application recorded (status: applied)')],
            [UK_GI],
        ),
        'search': ['The Crouch Valley', 'Crouch Valley', 'Essex Crouch Valley wine'],
    },
    'dk-rosnaes': {
        'year': None,
        'history': (
            'Røsnæs occupies a sun-exposed coastal peninsula on western Zealand (Sjælland), Denmark, covering the parishes of Røsnæs and Raklev on calcareous moraine over plastic clay. Its EU Protected Designation of Origin application (PDO-DK-03048, status: published) positions it to become Denmark’s second wine PDO after Dons, focused on cool-climate PIWI hybrids and Pinot Noir.',
            [(2026, 'EU PDO application published for objection period (PDO-DK-03048)')],
            [EU_ROS],
        ),
        'search': ['Rosnaes', 'Røsnæs', 'Rosnaes PDO Denmark'],
    },
}

SHORT = {
    'es-valdepenas': 'Selection of Valdepeñas estates from the checked official directory.',
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year']:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def wines_and_producers():
    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        if not p.exists():
            continue
        w = json.loads(p.read_text('utf8'))
        if isinstance(w.get('producers'), dict):
            w['producers']['selection_note'] = note
            p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in IBERIA_EU7.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in IBERIA_EU7.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(IBERIA_EU7), 'regions')
