"""Tier 6, sixth list, group 33 (27 Dec 2026): nine Mediterranean, Caucasus, Northern Europe & Asia appellations (545 curated total).

Greece (2): Amyntaio PDO, Dafnes PDO.
Cyprus (1): Pitsilia PDO.
Malta (1): Gozo / Għawdex DOK/PDO.
Georgia (1): Manavi PDO (Kakheti).
Moldova (1): Valul lui Traian IGP.
Bulgaria (1): Dolinata na Struma PDO.
United Kingdom (1): Darnibole PDO.
Japan (1): Yamagata GI (山形).

Run after t6_cee6.py, before build_curated.py. Safe to run again: every value is set, not appended.
All official Greek, Cypriot, Maltese, Georgian, Moldovan, Bulgarian, UK DEFRA, Japanese NTA and EU eAmbrosia
records cited here were read on 27 December 2026.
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

GR_MIN = S(
    'https://www.minagric.gr/images/stories/docs/agrotis/POP-PGE/2021/lista_POP_170122.pdf',
    'List of Greek Wine PDOs and Presidential Decrees (in Greek)',
    'Ministry of Rural Development and Food (MinAgric), Greece'
)
EU_AMY = EAMB('PDO-GR-A1395', 'Amyntaio (Αμύνταιο)')
EU_DAF = EAMB('PDO-GR-A1390', 'Dafnes (Δαφνές)')
EU_PIT = EAMB('PDO-CY-A1627', 'Pitsilia (Πιτσιλιά)')
EU_GOZ = EAMB('PDO-MT-A1629', 'Gozo / Għawdex (DOK Gozo)')

GE_MAN = S(
    'https://wine.gov.ge/En/Wine/10',
    'Appellation of Origin Specification: Manavi (Sakpatenti AO No. 788)',
    'National Wine Agency of Georgia (LEPL, Ministry of Environmental Protection and Agriculture)'
)
UK_MAN = S(
    'https://www.gov.uk/protected-food-drink-names/manavi-manavi',
    'მანავი Manavi: UK protected wine name and product specification',
    'Department for Environment, Food & Rural Affairs (UK GI register)'
)

MD_AGEPI = S(
    'https://www.db.agepi.md/GeogrIndications/Details.aspx?id=3212',
    'AGEPI National Register of Geographical Indications: VALUL LUI TRAIAN (IG-3)',
    'AGEPI, State Agency on Intellectual Property of the Republic of Moldova'
)
MD_ONVV = S(
    'https://wineofmoldova.com/en/valul-lui-traian-pgi-region/',
    'Valul lui Traian PGI (IGP) wine region specification overview',
    'National Office of Vine and Wine (ONVV), Republic of Moldova'
)
UK_VLT = S(
    'https://www.gov.uk/protected-food-drink-names/valul-lui-traian',
    'Valul lui Traian: UK protected geographical indication',
    'Department for Environment, Food & Rural Affairs (UK GI register)'
)

BG_MZH = S(
    'https://www.mzh.government.bg/media/filer_public/2022/01/17/bg_publicationvineyardstructuresurvey2020_Eu6EPSZ.pdf',
    'Structure of Vineyards in Bulgaria (PDO/PGI survey, in Bulgarian)',
    'Ministry of Agriculture and Food (MZH), Bulgaria'
)
EU_STR = EAMB('PDO-BG-A1473', 'Dolinata na Struma (Долината на Струма)')

UK_DAR = S(
    'https://www.gov.uk/protected-food-drink-names/darnibole',
    'Darnibole: UK Protected Designation of Origin (PDO) specification',
    'Department for Environment, Food & Rural Affairs (UK GI register)'
)
EU_DAR = EAMB('PDO-GB-N1636', 'Darnibole')

JP_NTA = S(
    'https://www.nta.go.jp/english/taxes/liquor_administration/02_3.htm',
    'Product Specification of Geographical Indication “山形 (Yamagata)” (Wine)',
    'National Tax Agency (NTA), Japan'
)
JP_LIST = S(
    'https://www.nta.go.jp/english/taxes/liquor_administration/geographical/02.htm',
    'Information on Geographical Indications (GIs) protected in Japan: Yamagata (designated 30 June 2021)',
    'National Tax Agency (NTA), Japan'
)

MED6 = {
    'gr-amyntaio': {
        'year': (1981, 'Protected as EU PDO Amyntaio on 11 June 1981 (PDO-GR-A1395)', GR_MIN),
        'history': (
            'Amyntaio sits on a cool high-altitude plateau (570–750 m) around Lakes Vegoritida and Petron in Florina, north-western Greece, making it the coolest Xinomavro appellation in the country. Protected as a Greek PDO since 1981, it is dedicated solely to Xinomavro, uniquely covering dry reds alongside still and sparkling rosés.',
            [(1981, 'Protected as an EU Protected Designation of Origin (PDO-GR-A1395, 11 June 1981)')],
            [GR_MIN, EU_AMY],
        ),
        'search': ['Amyntaio', 'Amyndeo', 'Αμύνταιο', 'Amyntaio PDO'],
    },
    'gr-dafnes': {
        'year': (1981, 'Protected as EU PDO Dafnes on 11 June 1981 (PDO-GR-A1390)', GR_MIN),
        'history': (
            'Dafnes lies on limestone-marl hillsides southwest of Heraklion in central Crete beneath Mount Psiloritis, where warm Mediterranean sunshine is tempered by northerly Aegean winds. Protected as a Greek PDO since 1981, it is dedicated to the indigenous red Liatiko grape in dry, fortified Vin Doux Naturel and sun-dried Liastos sweet styles.',
            [(1981, 'Protected as an EU Protected Designation of Origin (PDO-GR-A1390, 11 June 1981)')],
            [GR_MIN, EU_DAF],
        ),
        'search': ['Dafnes', 'Δαφνές', 'Dafnes Crete', 'Dafnes PDO'],
    },
    'cy-pitsilia': {
        'year': (2006, 'Protected as EU PDO Pitsilia on 17 February 2006 (PDO-CY-A1627)', EU_PIT),
        'history': (
            'Pitsilia is Cyprus’s highest-elevation mountain wine district, wrapping around the igneous volcanic peaks of the Troodos range on terraced slopes reaching over 1,200 m. Protected as an EU PDO since 2006, its cool mountain nights yield citrus-driven Xynisteri whites and structured, age-worthy Maratheftiko reds.',
            [(2006, 'Protected as an EU Protected Designation of Origin (PDO-CY-A1627, 17 February 2006)')],
            [EU_PIT],
        ),
        'search': ['Pitsilia', 'Πιτσιλιά', 'Pitsilia Cyprus', 'Pitsilia PDO'],
    },
    'mt-gozo': {
        'year': (2009, 'Protected as EU PDO / Maltese DOK Gozo (Għawdex) on 8 August 2009 (PDO-MT-A1629)', EU_GOZ),
        'history': (
            'Gozo (Għawdex) covers the entire second-largest island of the Maltese archipelago, where clay-limestone hillsides exposed to Mediterranean sea breezes ripen indigenous Girgentina and Ġellewża alongside international varieties. Protected as DOK Gozo and an EU PDO since 2009, it produces dry still white, rosé, red (including oak-aged Riżerva), sparkling and late-harvest wines.',
            [(2009, 'Protected as EU PDO / DOK Gozo (PDO-MT-A1629, 8 August 2009)')],
            [EU_GOZ],
        ),
        'search': ['Gozo', 'Għawdex', 'Ghawdex', 'DOK Gozo', 'Gozo Malta'],
    },
    'ge-manavi': {
        'year': None,  # already has verified 2006 Sakpatenti AO No. 788 in data/regions/ge-manavi.json
        'history': (
            'Manavi is a Georgian appellation of origin (Sakpatenti AO No. 788, registered 21 August 2006) on the south-western foothills of the Gombori Range in Outer Kakheti. Its official National Wine Agency specification is devoted exclusively to dry white wines made from Kakhuri Mtsvane.',
            [(2006, 'Registered as Georgian Appellation of Origin Manavi (Sakpatenti AO No. 788, 21 August 2006)'),
             (2020, 'Protected in the UK geographical indications register (31 December 2020)')],
            [GE_MAN, UK_MAN],
        ),
        'search': ['Manavi', 'მანავი', 'Manavi Kakheti', 'Manavi Mtsvane'],
    },
    'md-valul-lui-traian': {
        'year': None,  # already has verified 2013 AGEPI IG-3 in data/regions/md-valul-lui-traian.json
        'history': (
            'Valul lui Traian is Moldova’s southernmost Protected Geographical Indication (AGEPI IG-3, registered 1 November 2013), spanning seven districts across the Bugeac Steppe and Tigheci Hills from Leova and Cantemir to Cahul, Comrat and Vulcănești. Influenced by the Black Sea on carbonate chernozem soils, it covers still dry, late-harvest, liqueur and sparkling wines.',
            [(2013, 'Registered as Moldovan Protected Geographical Indication IGP Valul lui Traian (AGEPI IG-3, 1 November 2013)'),
             (2021, 'Protected in the UK geographical indications register')],
            [MD_AGEPI, MD_ONVV, UK_VLT],
        ),
        'search': ['Valul lui Traian', 'Valul lui Traian IGP', 'Moldova Valul lui Traian'],
    },
    'bg-dolinata-na-struma': {
        'year': (2007, 'Protected as EU PDO Dolinata na Struma on 10 May 2007 (PDO-BG-A1473)', EU_STR),
        'history': (
            'Dolinata na Struma (the Struma River Valley) stretches along south-western Bulgaria’s warmest viticultural corridor near the Greek border, channelling Mediterranean warmth up the river valley beneath the Pirin Mountains. Protected as an EU PDO since 2007, it centres on indigenous Broad-Leaved Melnik (Shiroka Melnishka Loza), Melnik 82 and Ranna Melnishka Loza reds alongside Rkatsiteli whites.',
            [(2007, 'Protected as an EU Protected Designation of Origin (PDO-BG-A1473, 10 May 2007)')],
            [BG_MZH, EU_STR],
        ),
        'search': ['Dolinata na Struma', 'Долината на Струма', 'Struma Valley', 'Struma Valley PDO'],
    },
    'gb-darnibole': {
        'year': (2017, 'Registered as EU PDO Darnibole on 19 May 2017 (PDO-GB-N1636); UK GI scheme registered 10 March 2021', UK_DAR),
        'history': (
            'Darnibole is a single-vineyard Protected Designation of Origin covering five hectares of Devonian slate slopes in northern Cornwall, south-west England. Registered as an EU PDO in May 2017 (and carried into the UK GI register in 2021), it is dedicated strictly to bone-dry, still white wine made 100% from Bacchus.',
            [(2017, 'Registered as an EU Protected Designation of Origin (PDO-GB-N1636, 19 May 2017)'),
             (2021, 'Registered under the UK Protected Geographical Food and Drink Names scheme (10 March 2021)')],
            [UK_DAR, EU_DAR],
        ),
        'search': ['Darnibole', 'Darnibole PDO', 'Darnibole Cornwall', 'Darnibole Bacchus'],
    },
    'jp-shan-xing': {
        'year': (2021, 'Designated as Japanese Geographical Indication GI “山形 (Yamagata)” for wine by the National Tax Agency on 30 June 2021', JP_LIST),
        'history': (
            'Yamagata (山形) is a cool northern-Honshu wine prefecture in the Tohoku region along the Sea of Japan, framed by heavy-snow mountain basins and alluvial fans. Designated by Japan’s National Tax Agency as Geographical Indication GI Yamagata for wine on 30 June 2021, it covers crisp, high-acid dry, sweet and sparkling white, red and rosé wines.',
            [(2021, 'Designated as Japanese Geographical Indication GI “山形 (Yamagata)” for wine (NTA, 30 June 2021)'),
             (2024, 'Protected in the UK geographical indications register (20 December 2024)')],
            [JP_NTA, JP_LIST],
        ),
        'search': ['Yamagata', '山形', 'GI Yamagata', 'Yamagata wine'],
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
    for rid, x in MED6.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in MED6.items():
        apply(rid, x)
    search_names()
    print(len(MED6), 'regions')
