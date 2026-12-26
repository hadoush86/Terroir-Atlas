"""Tier 5, fourth list, group 21 (26 Dec 2026): final nine curated wine regions across Europe (437 total).

Thermenregion, Weststeiermark (Austria); Graubünden / Grigioni (Switzerland);
Badacsony (Hungary); Kras (Slovenia); Slavonija (Croatia);
Rapsani (Greece); Khvanchkara (Georgia); Welsh (United Kingdom).

Run after t5_south4.py, before build_curated.py. Safe to run again: every value is set, not appended.
All Austrian Wine, RIS, Swiss Wine, Wines of Hungary (bor.hu), GOV.SI, Croatian Ministry of Agriculture,
Wines of Greece, National Wine Agency of Georgia, DEFRA/GOV.UK and eAmbrosia pages cited here were read
on 26 December 2026. Existing Austrian DAC fields (at_dac.py), Georgian styles (ge_styles.py) and
clean English EU/UK official_texts stay intact.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}
OWN = 'Summary, in our own words, of '

AT_TH = S('https://www.austrianwine.com/our-wine/winegrowing-regions/niederoesterreich-lower-austria/thermenregion',
          'Thermenregion', 'Austrian Wine Marketing Board')
AT_TH_DAC = S('https://www.austrianwine.com/press-media/news/news-1/article/austrias-thermenregion-finalises-the-dac-implementation-phase',
              'Austria’s Thermenregion finalises the DAC implementation phase (1 June 2023)', 'Austrian Wine Marketing Board')
AT_WS = S('https://www.austrianwine.com/our-wine/winegrowing-regions/steiermark/weststeiermark',
          'Weststeiermark', 'Austrian Wine Marketing Board')
AT_DAC = S('https://www.austrianwine.com/our-wine/strategy-for-origin-marketing/qualitaetswein-with-regional-typicity-dac',
           'Qualitätswein with regional typicity (DAC)', 'Austrian Wine Marketing Board')
AT_RIS_TH = S('https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20012293',
              'DAC-Verordnung „Thermenregion“ (Gesetzesnummer 20012293, in German)',
              'Rechtsinformationssystem des Bundes (RIS), Bundeskanzleramt')
AT_RIS_WS = S('https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20010440',
              'DAC-Verordnung „Weststeiermark“ (Gesetzesnummer 20010440, in German)',
              'Rechtsinformationssystem des Bundes (RIS), Bundeskanzleramt')

CH_GR = S('https://www.swisswine.com/en/swiss-wine-regions/german-speaking-switzerland-wine-region/graubuenden-en',
          'Grisons (Graubünden) wine region', 'Swiss Wine Promotion')
CH_DS = S('https://www.swisswine.com/en/swiss-wine-regions/german-speaking-switzerland-wine-region',
          'Wine region of German-speaking Switzerland', 'Swiss Wine Promotion')
CH_FOOD = S('https://www.swisswine.com/en/news/with-swiss-wine-throughout-the-year',
            'With Swiss wine throughout the year (30 April 2024)', 'Swiss Wine Promotion')

BOR_PUB = 'Wines of Hungary (bor.hu, Magyar Bor)'
BOR_BAD = S('https://bor.hu/en/badacsonyi-wine-district/', 'Badacsonyi Wine district', BOR_PUB)
BOR_BAD_HU = S('https://bor.hu/badacsonyi-borvidek/', 'Badacsonyi borvidék (in Hungarian)', BOR_PUB)
EU_BAD = S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
           'eAmbrosia single document PDO-HU-A1506 (Badacsony)', 'European Commission, eAmbrosia')

SI_GOV = S('https://www.gov.si/teme/vinogradnistvo-in-vinarstvo/',
           'Vinogradništvo in vinarstvo (Viticulture and winemaking, in Slovenian)',
           'Ministry of Agriculture, Forestry and Food of the Republic of Slovenia (GOV.SI)')
SI_GOV_Q = S('https://www.gov.si/teme/kakovost-in-oznacevanje-vina/',
             'Kakovost in označevanje vina (Wine quality and labelling, in Slovenian)',
             'Ministry of Agriculture, Forestry and Food of the Republic of Slovenia (GOV.SI)')
EU_KRAS = S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
            'eAmbrosia single document PDO-SI-A0616 (Kras)', 'European Commission, eAmbrosia')

HR_MIN = S('https://poljoprivreda.gov.hr/istaknute-teme/hrana-111/oznake-kvalitete/oznake-izvornosti-vina/229',
           'Oznake izvornosti vina (Protected designations of origin for wine, in Croatian)',
           'Ministry of Agriculture, Forestry and Fisheries of the Republic of Croatia (poljoprivreda.gov.hr)')
HR_UPUTA = S('https://poljoprivreda.gov.hr/UserDocsImages/dokumenti/poljoprivreda/vinogradarstvo/Uputa_za_oznacavanje_vina_20201224_15_04_21.pdf',
             'Uputa za označavanje vina prilikom stavljanja na tržište (Wine labelling guidance, in Croatian)',
             'Ministry of Agriculture, Forestry and Fisheries of the Republic of Croatia (poljoprivreda.gov.hr)')
EU_SLAV = S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
            'eAmbrosia single document PDO-HR-A1660 (Slavonija)', 'European Commission, eAmbrosia')

WOG = 'Wines of Greece (National Interprofessional Organization of Vine and Wine, EDOAO)'
WOG_RAP = S('https://winesofgreece.org/pdo/pdo-rapsani/', 'PDO Rapsani (ΠΟΠ Ραψάνη)', WOG)
WOG_KRA = S('https://winesofgreece.org/articles/krassato/', 'Krassato', WOG)
EU_RAP = S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
           'eAmbrosia single document PDO-GR-A0116 (Rapsani)', 'European Commission, eAmbrosia')

NWA = 'National Wine Agency of Georgia (LEPL, Ministry of Environmental Protection and Agriculture)'
UKGI = 'Department for Environment, Food & Rural Affairs (UK GI register); Open Government Licence v3.0'
NWA_KH = S('https://wine.gov.ge/En/Wine/19', 'Appellation of origin specification: Khvanchkara', NWA)
UKGI_KH = S('https://www.gov.uk/protected-food-drink-names/xvanchkara-khvanchkara',
            'ხვანჭკარა Khvanchkara: UK protected wine name and product specification', UKGI)

GB_W_REG = S('https://www.gov.uk/protected-food-drink-names/welsh',
             'Welsh: UK protected wine name (PDO)', 'DEFRA (GOV.UK)')
GB_W_PDO = S('https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/271312/pfn-welsh-wine-pdo.pdf',
             'Welsh Wine — Protected Designation of Origin (PDO) specification', 'DEFRA (GOV.UK)')
GB_QWS = S('https://www.gov.uk/government/publications/uk-quality-wine-schemes-guidance-still-wines/uk-quality-wine-schemes-guidance-still-wines',
           'UK Quality Wine Schemes guidance — still wines', 'DEFRA (GOV.UK)')
EU_WEL = S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
           'eAmbrosia single document PDO-GB-A1587 (Welsh)', 'European Commission, eAmbrosia')

EUROPE4 = {
    'at-thermenregion': {
        'year': (2023, 'Thermenregion DAC established from the 2023 vintage (DAC-Verordnung „Thermenregion“), completing Austria’s 18-region DAC system. The EU PDO register dates earlier Thermenregion protection from 15 November 1996.', [AT_TH_DAC, AT_RIS_TH]),
        'history': (
            'Named for the sulphurous thermal springs of Baden, viticulture south of Vienna reaches back more than 2,000 years to Roman legionnaires at Carnuntum and Vindobona and flourished in the Middle Ages under Cistercian monks from Burgundy—whose Heiligenkreuz Abbey still owns Freigut Thallern. From the 2023 vintage, Thermenregion DAC became the 18th and final Austrian winegrowing region to join the DAC origin system.',
            [(2023, 'Thermenregion DAC takes effect from the 2023 vintage, completing Austria’s 18 DAC regions')],
            [AT_TH, AT_TH_DAC, AT_RIS_TH],
        ),
        'search': ['thermenregion', 'thermenregion dac', 'gumpoldskirchen', 'tattendorf'],
    },
    'at-weststeiermark': {
        'year': (2018, 'Weststeiermark DAC established from the 2018 vintage (DAC-Verordnung „Weststeiermark“).', [AT_WS, AT_RIS_WS]),
        'history': (
            'The smallest winegrowing region in Styria (Steiermark) has been cultivated since Illyrian, Celtic and Roman times and is known as “Schilcherland” for its crisp, pink-hued Schilcher wine made from native Blauer Wildbacher. Weststeiermark DAC was introduced from the 2018 vintage, making it the only Styrian region permitted to label Schilcher under its regional DAC alongside classic Styrian dry whites.',
            [(2018, 'Weststeiermark DAC takes effect from the 2018 vintage, protecting Schilcher and regional whites')],
            [AT_WS, AT_RIS_WS],
        ),
        'search': ['weststeiermark', 'weststeiermark dac', 'west styria', 'schilcherland', 'schilcher'],
    },
    'ch-graubunden-grigioni': {
        'history': (
            'Documented viticulture in Graubünden begins in 765, when Bishop Tello of Chur bequeathed a vineyard near Ilanz to Disentis monastery; by 800 church vineyards reached 1,200 m in the Bündner Oberland and Lower Engadine. Schloss Salenegg in Maienfeld has made wine since 1068, a Malans Completer vineyard is recorded in 1321, and until 1600 white grapes such as Elbling prevailed before Pinot Noir became the canton’s flagship.',
            [(765, 'Bishop Tello of Chur bequeaths a vineyard near Ilanz to Disentis monastery'),
             (1068, 'Schloss Salenegg in Maienfeld begins producing wine'),
             (1321, 'First written record of a Completer vineyard in Malans'),
             (1582, 'Neubruchtorkel wine cellar built in Chur')],
            [CH_GR],
        ),
        'land': (
            OWN + 'the Swiss Wine Promotion Graubünden regional guide.\n\n'
            'Just over 400 ha of vineyards (about 3% of Switzerland’s vineyard area; 72% red, 28% white) line the Rhine Valley from Bonaduz to Fläsch, anchored by the four Bündner Herrschaft villages of Fläsch, Maienfeld, Jenins and Malans plus the Chur Rhine Valley. Sheltered by Alpine peaks on calcareous, chalky soils, the area benefits from warm Föhn winds (“grape cookers”) and wide day–night temperature swings ideal for Pinot Noir (68%, 287 ha), Müller-Thurgau (8%), Chardonnay (6%), Pinot Gris (3%) and the rare native Completer.',
            [CH_GR, CH_DS],
        ),
        'search': ['graubunden', 'graubünden', 'grigioni', 'grisons', 'bundner herrschaft', 'bündner herrschaft'],
    },
    'hu-badacsony': {
        'year': (None, 'No single earlier national founding year is given in the checked sources: vineyards date to Roman and 11th-century records, the 1936 wine law reorganised the district, the EU register dates PDO protection from 17 February 2006, and Wines of Hungary notes Badacsony’s first modern PDO product specification in 2012 (amended 2018).', [BOR_BAD, BOR_BAD_HU]),
        'history': (
            'Planted on the volcanic slopes overlooking Lake Balaton under Roman Emperor Probus, Badacsony viticulture revived on 11th-century royal and monastic estates and reached high renown in the 18th century under the Festetics and Esterházy families, when native Kéknyelű was already established alongside Furmint. After 19th-century phylloxera, growers built 4–5 m basalt retaining walls; the 1936 wine law reorganised the district (amended 1941), EU PDO protection dates from 2006, and Badacsony’s modern PDO specification (2012, amended 2018 for sparkling styles) introduced dedicated single-hill white wines.',
            [(1936, 'Hungarian wine law reorganises the district as Badacsony-Balatonfüred-Csopak (amended 1941)'),
             (2006, 'EU wine register dates Badacsony PDO protection from 17 February'),
             (2012, 'First modern Badacsony PDO product specification introduces single-hill white wine rules'),
             (2018, 'PDO specification amended to include sparkling and semi-sparkling wines')],
            [BOR_BAD, BOR_BAD_HU, EU_BAD],
        ),
        'search': ['badacsony', 'badacsonyi', 'szent gyorgy-hegy', 'szent györgy-hegy'],
    },
    'si-kras': {
        'year': (None, 'No single earlier national founding year is given in the checked sources; Slovenia’s Ministry of Agriculture lists Kras among the country’s Protected Designations of Origin (ZOP), and the EU register dates protection from 17 February 2006.', [SI_GOV_Q, EU_KRAS]),
        'history': (
            'Set on the limestone Karst plateau between the Gulf of Trieste, the Vipava Valley and the Brkini hills in western Slovenia’s Primorska wine region, Kras accounts for 9.34% of Primorska’s vineyards (3.8% of Slovenia’s total) across two sub-districts—Kraška planota and Vrhe—and preserves the traditional *osmica* eight-day farm cellar sale. Slovenia joined the OIV in 1993 and protects Kras as a national and EU Protected Designation of Origin (ZOP/PDO, EU protection from 17 February 2006), famous for its distinct Teran PTP red made from Refošk on iron-rich *jerina* soils.',
            [(1993, 'Slovenia joins the International Organisation of Vine and Wine (OIV)'),
             (2006, 'EU wine register dates Kras PDO protection from 17 February')],
            [SI_GOV, SI_GOV_Q, EU_KRAS],
        ),
        'search': ['kras', 'karst', 'kras slovenia', 'teran'],
    },
    'hr-slavonija': {
        'year': (None, 'No single earlier national founding year is given in the checked sources; Croatia’s Ministry of Agriculture lists Slavonija among Croatia’s Protected Designations of Origin (ZOI), and the EU register dates PDO protection from 1 July 2013.', [HR_MIN, EU_SLAV]),
        'history': (
            'Continental Croatia’s benchmark white-wine Protected Designation of Origin spans the gentle hills of Papuk, Krndija, Dilj and eastern Bilogora, including the famed Požega Valley (*Vallis Aurea*) vineyards of Venje, Mitrovac, Kaptol and Kutjevo. Listed by Croatia’s Ministry of Agriculture among Croatia’s EU Protected Designations of Origin (ZOI/PDO), Slavonija entered the EU PDO register on 1 July 2013 upon Croatia’s EU accession, with traditional Croatian quality terms (*Kvalitetno vino KZP*, *Vrhunsko vino KZP*) formally protected at EU level in 2019.',
            [(2013, 'EU wine register dates Slavonija PDO protection from 1 July upon Croatia’s EU accession'),
             (2019, 'EU Implementing Regulation 2019/1718 protects Croatian traditional wine terms including Vrhunsko and Kvalitetno vino KZP')],
            [HR_MIN, HR_UPUTA, EU_SLAV],
        ),
        'land': (
            OWN + 'the EU PDO-HR-A1660 (Slavonija) single document.\n\n'
            'Most vineyards sit on the rolling hillsides and foothills of the central Slavonian mountains (Papuk, Krndija, Dilj) and eastern Bilogora, extending to Pleistocene loess terraces and southern exposures around the Požega Valley (*Vallis Aurea*: Venje, Mitrovac, Kaptol and Kutjevo) and north towards the Drava plain. Light, well-drained loess and silicate-rich skeletal soils impart distinct minerality. The continental climate provides 1,450–1,550 °C growing-season effective heat sum and 714–890 mm evenly distributed annual rainfall, ideally ripening Graševina alongside Riesling, Chardonnay, Pinot Gris, Sauvignon Blanc, Frankovka, Pinot Noir, Zweigelt and Bordeaux reds.',
            [EU_SLAV, HR_MIN],
        ),
        'search': ['slavonija', 'slavonia', 'kutjevo', 'pozega valley', 'vallis aurea'],
    },
    'gr-rapsani': {
        'year': (1971, 'PDO Rapsani was established in 1971 (Wines of Greece). The EU register dates its protection from 11 June 1981.', [WOG_RAP]),
        'history': (
            'Centred on the village of Rapsani—whose Byzantine predecessor dates to the 10th century AD—and the neighbouring slopes of Pyrgetos and Ambelakia along the lower reaches of Mount Olympus above the Vale of Tempe, Rapsani’s sturdy reds were praised from Byzantine times through the 18th–20th centuries. Established as a Greek PDO in 1971 (EU protection from 11 June 1981), the zone was kept alive solely by Tsantali until 2005, since when additional wineries have joined.',
            [(1971, 'PDO Rapsani production zone established'),
             (1981, 'EU wine register dates PDO Rapsani protection from 11 June'),
             (2005, 'Additional producers begin bottling PDO Rapsani alongside long-time sole producer Tsantali')],
            [WOG_RAP, EU_RAP],
        ),
        'search': ['rapsani', 'pdo rapsani', 'ραψανη', 'ραψάνη'],
    },
    'ge-khvanchkara': {
        'history': (
            'Documented in *The Caucasian Winery Essay* (1875) as one of Racha’s finest viticultural enclaves, the naturally semi-sweet red made from indigenous Aleksandrouli and Mujuretuli gained renown from the 1870s as “Kipiani Wine”—winning a medal in Batumi (1900) and a Grand Prix in Belgium (1907). Renamed Khvanchkara in 1930 and industrially stabilised from 1942, it was registered by Sakpatenti as Georgia’s Appellation of Origin No. 1 (14 July 2005 per the National Wine Agency) and is also protected in the UK (from 31 December 2020).',
            [(1875, 'The Caucasian Winery Essay identifies Khvanchkara, Tola, Bugeuli and Tsesi as Racha’s top sites'),
             (1907, '“Kipiani Wine” wins a Grand Prix at the International Exhibition in Belgium'),
             (1930, '“Kipiani Wine” is renamed Khvanchkara'),
             (2005, 'Registered as Georgia’s Appellation of Origin No. 1 (14 July, National Wine Agency)')],
            [NWA_KH, UKGI_KH],
        ),
        'land': (
            OWN + 'the National Wine Agency of Georgia and UK GI product specification for Khvanchkara.\n\n'
            'A sheltered mountain micro-zone along both banks of the River Rioni in Racha’s Ambrolauri district (plus Alpana and Orbeli in Tsageri), on southern slopes of the Lechkhumi Ridge and northern slopes of the Racha Ridge at 450–750 m elevation. Rocky limestone humus-carbonate and alluvial-clay soils absorb and radiate heat in a humid valley climate with moderately cold winters and warm, drier summers (1,900–2,000 sunshine hours, 1,050–1,100 mm annual rain, active heat sum >3,500°), ripening Aleksandrouli and Mujuretuli to at least 24% sugar for late-October harvest.',
            [NWA_KH, UKGI_KH],
        ),
        'search': ['khvanchkara', 'xvanchkara', 'racha khvanchkara'],
    },
    'gb-welsh': {
        'year': (2011, 'Protected as a Protected Designation of Origin (PDO) in the EU from 29 December 2011 and registered under the UK Geographical Indication scheme on 10 March 2021 (DEFRA / GOV.UK).', [GB_W_REG]),
        'history': (
            'Grown close to the northern viticultural limit above 49.9° N, Welsh wine gained EU Protected Designation of Origin status on 29 December 2011 (PDO-GB-A1587) and was registered under the UK Geographical Indication scheme on 10 March 2021. The PDO covers both aromatic cool-climate still wines from roughly 80 permitted grape varieties and bottle-fermented Welsh Quality Sparkling Wine restricted to six classic varieties.',
            [(2011, 'Welsh Wine is registered as an EU Protected Designation of Origin (29 December)'),
             (2021, 'Welsh PDO is registered under the UK Geographical Indication scheme (10 March)')],
            [GB_W_REG, GB_W_PDO, GB_QWS],
        ),
        'search': ['welsh wine', 'welsh pdo', 'wales wine', 'gwin cymreig'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if 'year' in x:
        y, note, srcs = x['year']
        if y is not None:
            d.setdefault('classification', {})['year_created'] = {'value': y, 'unit': 'year', 'sources': srcs, 'note': note}
        else:
            d.setdefault('classification', {})['year_created'] = {'value': None, 'sources': srcs, 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    if 'land' in x:
        d.setdefault('official_texts', {})['link'] = {'text': x['land'][0], 'lang': 'en', 'machine_translated': False, 'sources': x['land'][1]}
    if isinstance(d.get('completeness'), dict):
        if d['completeness'].get('phase') == 'index':
            d['completeness']['phase'] = 'partial'
        if 'missing' in d['completeness']:
            d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m not in ('all content groups', 'soil, history, highlights, food')]
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in EUROPE4.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in EUROPE4.items():
        apply(rid, x)
    search_names()
    print(len(EUROPE4), 'regions')
