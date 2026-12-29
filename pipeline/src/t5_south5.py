"""Tier 5, fifth list, group 28 (27 Dec 2026): nine Southern Hemisphere GI/WO/DO/IG appellations (500 curated total!).

Australia (3): Pyrenees (VIC), Mudgee (NSW), Wrattonbully (SA).
New Zealand (2): Waipara Valley (Canterbury), Kumeu (Auckland).
South Africa (2): Cape Agulhas WO District, Simonsberg-Stellenbosch WO Ward.
Chile (1): Puente Alto (Valle del Maipo, Andes).
Argentina (1): Famatina IG (La Rioja).

Run after t5_na5.py, before build_curated.py. Safe to run again: every value is set, not appended.
All Wine Australia, IPONZ, SAWIS, BCN LeyChile (Decreto 464) and INV Argentina records cited here were read on 27 December 2026.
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
    'https://www.iponz.govt.nz/about-ip/geographical-indications/register/?location=nz&type=wine',
    'New Zealand Geographical Indications Register (Wine)',
    'Intellectual Property Office of New Zealand (IPONZ)'
)
ZA_SAWIS = S(
    'https://www.sawis.co.za/cert/download/Production_areas.pdf',
    'Production Areas Defined in Terms of the Wine of Origin Scheme (Liquor Products Act 60 of 1989)',
    'South African Wine Industry Information & Systems (SAWIS)'
)
CL_464 = S(
    'https://www.bcn.cl/leychile/Navegar?idNorma=13601',
    'Decreto 464 de 1994 (Ministerio de Agricultura): Zonificación Vitícola de Chile (in Spanish)',
    'Biblioteca del Congreso Nacional de Chile (LeyChile)'
)
CL_464_ORIG = S(
    'https://www.bcn.cl/leychile/Navegar/imprimir?idNorma=13601&idVersion=1995-05-26',
    'Decreto 464 (original published text, 26 May 1995): Área Puente Alto (in Spanish)',
    'Biblioteca del Congreso Nacional de Chile (LeyChile)'
)
AR_INV = S(
    'https://www.argentina.gob.ar/normativa/nacional/norma-79896/texto',
    'Resolución INV C.32/2002: Reconocimiento de oficio de la Indicación Geográfica Famatina (in Spanish)',
    'Instituto Nacional de Vitivinicultura (INV), Argentina'
)

SOUTH5 = {
    'au-pyrenees': {
        'year': None,
        'history': (
            'Pyrenees lies in Western Victoria around Avoca, Moonambel and Redbank on the eastern flank of the Pyrenees Ranges (named by explorer Thomas Mitchell in 1836), where rocky quartz-and-shale slopes rise to 450 m. Entered on the Wine Australia Register of Protected GIs on 29 June 2000, it is known for savoury, eucalyptus-tinged Shiraz and Cabernet Sauvignon alongside traditional-method sparkling wine.',
            [(2000, 'Entered on the Wine Australia Register of Protected GIs (29 June 2000)')],
            [AU_GI, AU_BLEND],
        ),
        'search': ['Pyrenees Australia', 'Pyrenees Victoria', 'Pyrenees GI'],
    },
    'au-mudgee': {
        'year': None,
        'history': (
            'Mudgee sits in a high-elevation valley (450–600 m) on the western side of the Great Dividing Range in New South Wales’s Central Ranges Zone, where vines have been grown continuously since the 1850s. Entered on the Wine Australia Register of Protected GIs on 24 August 2000, its sunny continental days and cool nights ripen structured Cabernet Sauvignon, Shiraz and Chardonnay.',
            [(2000, 'Entered on the Wine Australia Register of Protected GIs (24 August 2000)')],
            [AU_GI, AU_BLEND],
        ),
        'search': ['Mudgee', 'Mudgee GI', 'Mudgee NSW'],
    },
    'au-wrattonbully': {
        'year': None,
        'history': (
            'Wrattonbully sits immediately north of Coonawarra inside South Australia’s Limestone Coast Zone on ancient coastal limestone ridges topped with iron-rich terra rossa clay loam. Entered on the Wine Australia Register of Protected GIs on 5 July 2005, its slightly elevated rolling dunes provide natural frost drainage for Cabernet Sauvignon, Shiraz and Merlot.',
            [(2005, 'Entered on the Wine Australia Register of Protected GIs (5 July 2005)')],
            [AU_GI, AU_BLEND],
        ),
        'search': ['Wrattonbully', 'Wrattonbully GI', 'Limestone Coast Wrattonbully'],
    },
    'nz-waipara-valley': {
        'year': None,
        'history': (
            'Waipara Valley occupies a sheltered basin in North Canterbury on New Zealand’s South Island, protected from cool Pacific easterlies by the Teviotdale Hills while limestone-rich Omihi slopes and gravelly valley floors warm under dry north-west Foehn winds. Registered as a New Zealand Geographical Indication in 2018 (IPONZ IP 1010).',
            [(2018, 'Registered as a New Zealand Geographical Indication (IPONZ IP 1010)')],
            [NZ_IPONZ],
        ),
        'search': ['Waipara Valley', 'Waipara', 'Waipara Canterbury'],
    },
    'nz-kumeu': {
        'year': None,
        'history': (
            'Kumeu lies just north-west of Auckland on New Zealand’s North Island, where Croatian-immigrant families established vineyards in the 1930s–1940s on clay-rich soils moderated by the Tasman Sea and Waitematā Harbour. Registered as a New Zealand Geographical Indication in 2018 (IPONZ IP 1013), it is anchored by cool-maritime Chardonnay and Pinot Gris.',
            [(2018, 'Registered as a New Zealand Geographical Indication (IPONZ IP 1013)')],
            [NZ_IPONZ],
        ),
        'search': ['Kumeu', 'Kumeu GI', 'Kumeu Auckland'],
    },
    'za-cape-agulhas': {
        'year': None,
        'history': (
            'Cape Agulhas is South Africa’s southernmost Wine of Origin district in the Cape South Coast region—encompassing the cool, wind-swept Elim ward near Africa’s southern tip where the Atlantic and Indian oceans meet. Defined under South Africa’s Wine of Origin Scheme (Liquor Products Act 60 of 1989) on iron-rich ferricrete (koffieklip) and slate soils.',
            [(2020, 'Protected on the UK Geographical Indications register (31 December 2020)')],
            [ZA_SAWIS],
        ),
        'search': ['Cape Agulhas', 'Kaap Agulhas', 'Cape Agulhas WO'],
    },
    'za-simonsberg-stellenbosch': {
        'year': None,
        'history': (
            'Simonsberg-Stellenbosch is a hillside Wine of Origin ward on the western and southern foothills of the Simonsberg massif inside Stellenbosch District (Coastal Region, Western Cape), where weathered granite and sandstone slopes look out toward False Bay breezes. Defined under South Africa’s Wine of Origin Scheme (Liquor Products Act 60 of 1989).',
            [(2020, 'Protected on the UK Geographical Indications register (31 December 2020)')],
            [ZA_SAWIS],
        ),
        'search': ['Simonsberg-Stellenbosch', 'Simonsberg Stellenbosch', 'Simonsberg'],
    },
    'cl-puente-alto': {
        'year': (1994, 'Named as an Área of Valle del Maipo in Decreto 464 de 1994 (published 26 May 1995; updated Decreto 56 de 2018 to include La Pintana)', CL_464_ORIG),
        'history': (
            'Puente Alto occupies an ancient rocky alluvial terrace on the northern bank of the Maipo River at the foot of the Andes south-east of Santiago (around 650 m elevation), cooled nightly by cold mountain air descending the Maipo canyon. Named as a Chilean Área in Decreto 464 of 1994 (with the "Andes" geographical term), it is a core site for Chilean Cabernet Sauvignon.',
            [(1994, 'Named as Área Puente Alto inside Valle del Maipo in Decreto 464 de 1994 (published 26 May 1995)'),
             (2018, 'Decreto 56 de 2018 updated the legal boundary to include Puente Alto and La Pintana communes')],
            [CL_464_ORIG, CL_464],
        ),
        'search': ['Puente Alto', 'Puente Alto Maipo', 'Puente Alto Chile'],
    },
    'ar-famatina': {
        'year': None,
        'history': (
            'Famatina lies in the high desert valleys of La Rioja province in north-western Argentina between the Sierra de Velasco and the snow-capped Sierra de Famatina (roughly 900–1,400 m elevation), irrigated by Andean snowmelt. Recognised as an Argentine Indicación Geográfica by INV Resolution C.32/2002, it is a heartland for aromatic Torrontés Riojano alongside Malbec and Syrah.',
            [(2002, 'Recognised as an Argentine Indicación Geográfica by INV Resolution C.32/2002')],
            [AR_INV],
        ),
        'search': ['Famatina', 'Valles del Famatina', 'Famatina La Rioja'],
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
    for rid, x in SOUTH5.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in SOUTH5.items():
        apply(rid, x)
    search_names()
    print(len(SOUTH5), 'regions')
