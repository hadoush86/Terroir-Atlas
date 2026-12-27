"""Tier 6, sixth list, group 32 (27 Dec 2026): nine Central & Eastern European PDO/DAC/AOC/OEM/ZOP/ZOI/DOC appellations (536 curated total).

Austria (1): Ruster Ausbruch DAC.
Switzerland (1): Genève AOC.
Hungary (2): Sopron OEM, Etyek-Buda OEM.
Slovenia (1): Bela krajina ZOP.
Croatia (1): Hrvatsko Podunavlje ZOI.
Czech Republic (1): Mikulovská.
Slovakia (1): Nitrianska.
Romania (1): Murfatlar DOC.

Run after t6_iberia6.py, before build_curated.py. Safe to run again: every value is set, not appended.
All RIS, Canton of Geneva (silgeneve.ch), Swiss Federal Office for Agriculture (BLW/OFAG), Hungarian Ministry of Agriculture
(NJT/kormany.hu), GOV.SI, Croatian Ministry of Agriculture/Narodne novine, eAGRI, Slov-Lex, ONVPV Romania and EU eAmbrosia
records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

RIS_RUS = S(
    'https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20011292',
    'DAC-Verordnung „Ruster Ausbruch“ (BGBl. II Nr. 431/2020; Gesetzesnummer 20011292)',
    'Rechtsinformationssystem des Bundes (RIS), Austria'
)
EU_RUS = EAMB('PDO-AT-02769', 'Ruster Ausbruch')

CH_GE_RVV = S(
    'https://silgeneve.ch/legis/data/rsg_m2_50p05.htm',
    'rsGE M 2 50.05: Règlement sur la vigne et les vins de Genève (RVV)',
    'Canton de Genève, Recueil systématique genevois (SIL Genève)'
)
CH_BLW = S(
    'https://www.blw.admin.ch/dam/it/sd-web/bQQd5jj01Ivw/AOC_KUB-AOC_DOC_1er%20janvier%202026.pdf',
    'Répertoire suisse des AOC viticoles (AOC Genève)',
    'Office fédéral de l’agriculture (OFAG/BLW), Switzerland'
)

HU_OEM = S(
    'https://boraszat.kormany.hu/termekleirasok2',
    'Termékleírások (Hungarian Wine PDO/PGI Product Specifications, in Hungarian)',
    'Agrárminisztérium (Hungarian Ministry of Agriculture)'
)
HU_NJT = S(
    'https://njt.hu/jogszabaly/2009-127-20-82',
    '127/2009. (IX. 29.) FVM rendelet: Hungarian wine districts and PDO rules (in Hungarian)',
    'Nemzeti Jogszabálytár (NJT), Hungary'
)
EU_SOP = EAMB('PDO-HU-A1504', 'Sopron')
EU_ETY = EAMB('PDO-HU-A1350', 'Etyek-Buda')

SI_GOV = S(
    'https://www.gov.si/teme/kakovost-in-oznacevanje-vina/',
    'Kakovost in označevanje vina: ZOP Product Specifications (in Slovenian)',
    'Ministrstvo za kmetijstvo, gozdarstvo in prehrano (GOV.SI), Slovenia'
)
EU_BEL = EAMB('PDO-SI-A0878', 'Bela krajina')

HR_AGR = S(
    'https://poljoprivreda.gov.hr/istaknute-teme/hrana-111/oznake-kvalitete/oznake-izvornosti-vina/229',
    'Oznake izvornosti vina: Hrvatsko Podunavlje ZOI (in Croatian)',
    'Ministarstvo poljoprivrede (Ministry of Agriculture, Croatia)'
)
HR_NN = S(
    'https://narodne-novine.nn.hr/clanci/sluzbeni/2010_12_141_3583.html',
    'Pravilnik o zaštićenim oznakama izvornosti i zaštićenim oznakama zemljopisnog podrijetla vina (NN 141/2010)',
    'Narodne novine, Republic of Croatia'
)
EU_POD = EAMB('PDO-HR-A1655', 'Hrvatsko Podunavlje')

CZ_AGR = S(
    'https://eagri.cz/public/app/rvpub/home.startup',
    'Registr vinic / Mikulovská wine sub-region registry (in Czech)',
    'Ministerstvo zemědělství (Ministry of Agriculture, Czech Republic)'
)
EU_MIK = EAMB('PDO-CZ-A0897', 'Mikulovská')

SK_SLX = S(
    'https://www.slov-lex.sk/ezbierky/pravne-predpisy/SK/ZZ/2009/313/',
    'Zákon č. 313/2009 Z. z. o vinohradníctve a vinárstve: Nitrianska vinohradnícka oblasť (in Slovak)',
    'Slov-Lex, Ministry of Justice of the Slovak Republic'
)
EU_NIT = EAMB('PDO-SK-A1357', 'Nitrianska')

RO_MUR = S(
    'https://www.onvpv.ro/ro/doc/murfatlar',
    'DOC Murfatlar: Caiet de sarcini (modified per Regulation (EU) 2024/2042)',
    'Oficiul Național al Viei și Produselor Vitivinicole (ONVPV), Romania'
)
EU_MUR = EAMB('PDO-RO-A0624', 'Murfatlar')

CEE6 = {
    'at-ruster-ausbruch': {
        'year': (2020, 'Ruster Ausbruch DAC established by Federal Ordinance BGBl. II Nr. 431/2020 (in force 8 October 2020); EU PDO-AT-02769 registered 30 April 2024', RIS_RUS),
        'history': (
            'Ruster Ausbruch DAC is a single-town botrytis sweet-wine appellation restricted exclusively to the Free City of Rust (Freistadt Rust) on the western shore of Lake Neusiedl in Burgenland, where autumn lake mist fosters noble rot on east-facing crystalline-slate and limestone slopes. Codified as a DAC in October 2020, it requires selective hand-harvesting of botrytised white Qualitätswein berries at a minimum 30° KMW must weight, vinified and bottled in Rust.',
            [(2020, 'Ruster Ausbruch DAC established by Federal Ordinance BGBl. II Nr. 431/2020 (in force 8 October 2020)'),
             (2024, 'Registered as an EU Protected Designation of Origin (PDO-AT-02769, 30 April 2024)')],
            [RIS_RUS, EU_RUS],
        ),
        'search': ['Ruster Ausbruch', 'Ruster Ausbruch DAC', 'Rust Burgenland'],
    },
    'ch-geneve': {
        'year': (1988, 'AOC Genève established in 1988 as Switzerland’s first cantonal AOC; regulated under rsGE M 2 50.05 (RVV)', CH_GE_RVV),
        'history': (
            'Genève AOC spans Switzerland’s third-largest winegrowing canton across three subzones—Mandement (west of the Rhône), Entre Arve et Rhône and Entre Arve et Lac—framed by the Jura and Alps at the western tip of Lake Geneva. Established in 1988 as Switzerland’s first cantonal AOC and governed by the cantonal Règlement sur la vigne et les vins de Genève (RVV), it encompasses AOC Genève and AOC Premier Cru tiers.',
            [(1988, 'AOC Genève introduced as Switzerland’s first cantonal Appellation d’Origine Contrôlée'),
             (2026, 'Listed in the Swiss Federal Office for Agriculture (OFAG/BLW) AOC directory and governed by rsGE M 2 50.05')],
            [CH_GE_RVV, CH_BLW],
        ),
        'search': ['Genève', 'Geneve', 'Geneva AOC', 'AOC Genève'],
    },
    'hu-sopron': {
        'year': (2006, 'Protected as EU PDO Sopron on 17 February 2006 (PDO-HU-A1504); regulated under Hungarian FVM Decree 127/2009', HU_NJT),
        'history': (
            'Sopron lies in north-western Hungary on the Austrian border along the southern shore of Lake Fertő (Neusiedler See) and the crystalline-schist slopes of the Sopron Hills. Protected as an EU PDO since 2006 and codified under Hungarian FVM Decree 127/2009, its cool Alpine-influenced climate centres on Kékfrankos reds alongside crisp whites, rosés and late-harvest wines.',
            [(2006, 'Protected as an EU Protected Designation of Origin (PDO-HU-A1504, 17 February 2006)'),
             (2009, 'Wine district boundaries codified under Hungarian FVM Decree 127/2009')],
            [HU_OEM, HU_NJT, EU_SOP],
        ),
        'search': ['Sopron', 'Soproni', 'Sopron OEM'],
    },
    'hu-etyek-buda': {
        'year': (2006, 'Protected as EU PDO Etyek-Buda on 17 February 2006 (PDO-HU-A1350); regulated under Hungarian FVM Decree 127/2009', HU_NJT),
        'history': (
            'Etyek-Buda sits on breezy limestone and loess hills immediately west of Budapest across the Etyek, Buda and Velence sub-districts. Protected as an EU PDO since 2006 and codified under Hungarian FVM Decree 127/2009, its cool mesoclimate produces crisp aromatic dry whites and traditional-method sparkling wines (pezsgő).',
            [(2006, 'Protected as an EU Protected Designation of Origin (PDO-HU-A1350, 17 February 2006)'),
             (2009, 'Wine district boundaries codified under Hungarian FVM Decree 127/2009')],
            [HU_OEM, HU_NJT, EU_ETY],
        ),
        'search': ['Etyek-Buda', 'Etyek-Budai', 'Etyek'],
    },
    'si-bela-krajina': {
        'year': (2006, 'Protected as EU PDO / Slovenian ZOP Bela krajina on 17 February 2006 (PDO-SI-A0878)', SI_GOV),
        'history': (
            'Bela krajina is a sunlit karst-limestone wine district in south-eastern Slovenia (Posavje), tucked between the Gorjanci range and the Kolpa river along the Croatian border around Metlika, Črnomelj and Semič. Protected as an EU PDO (ZOP) since 2006, it is defined by fresh blended whites (Belokranjec), ruby Modra Frankinja blends, young Portugalka and sweet predikat wines.',
            [(2006, 'Protected as an EU Protected Designation of Origin / ZOP (PDO-SI-A0878, 17 February 2006)')],
            [SI_GOV, EU_BEL],
        ),
        'search': ['Bela krajina', 'White Carniola', 'Belokranjec'],
    },
    'hr-hrvatsko-podunavlje': {
        'year': (2010, 'Listed as Croatian ZOI Hrvatsko Podunavlje under Pravilnik NN 141/2010 (EU PDO-HR-A1655 upon accession on 1 July 2013)', HR_NN),
        'history': (
            'Hrvatsko Podunavlje spans eastern Croatia’s Danube riverlands across Baranja, Erdut and Srijem (Ilok), where thick loess plateaus and warm continental summers moderated by the Danube ripen Graševina (Welschriesling), Traminac and Frankovka. Listed as a Croatian ZOI in 2010 and protected as an EU PDO on Croatia’s 2013 accession.',
            [(2010, 'Hrvatsko Podunavlje listed as Croatian ZOI under Pravilnik NN 141/2010'),
             (2013, 'Protected as an EU Protected Designation of Origin (PDO-HR-A1655, 1 July 2013)')],
            [HR_NN, HR_AGR, EU_POD],
        ),
        'search': ['Hrvatsko Podunavlje', 'Croatian Danube', 'Ilok', 'Baranja'],
    },
    'cz-mikulovska': {
        'year': (2006, 'Protected as EU PDO Mikulovská on 17 February 2006 (PDO-CZ-A0897)', CZ_AGR),
        'history': (
            'Mikulovská is the warmest wine sub-region of southern Moravia in the Czech Republic, anchored by the white Jurassic limestone cliffs of the Pálava Hills around Mikulov, Valtice and Pavlov near the Austrian border. Protected as an EU PDO since 2006, it is centred on mineral Ryzlink Vlašský (Welschriesling), aromatic Pálava and late-harvest whites.',
            [(2006, 'Protected as an EU Protected Designation of Origin (PDO-CZ-A0897, 17 February 2006)')],
            [CZ_AGR, EU_MIK],
        ),
        'search': ['Mikulovská', 'Mikulovska', 'Mikulov', 'Palava Moravia'],
    },
    'sk-nitrianska': {
        'year': (2006, 'Protected as EU PDO Nitrianska on 17 February 2006 (PDO-SK-A1357); codified in Slovak Wine Act 313/2009 Z. z.', SK_SLX),
        'history': (
            'Nitrianska (Nitrianska vinohradnícka oblasť) stretches across the southern foothills of the Považský Inovec and Tribeč mountains into the Danubian Lowland of western Slovakia around Nitra, Topoľčany, Zlaté Moravce and Vráble. Protected as an EU PDO since 2006 and codified under Slovak Act 313/2009 Z. z., it produces crisp, high-acid whites, fruity reds and traditional Sekts.',
            [(2006, 'Protected as an EU Protected Designation of Origin (PDO-SK-A1357, 17 February 2006)'),
             (2009, 'Codified in Slovak Viticulture and Winemaking Act 313/2009 Z. z.')],
            [SK_SLX, EU_NIT],
        ),
        'search': ['Nitrianska', 'Nitrianske', 'Nitra Slovakia'],
    },
    'ro-murfatlar': {
        'year': (2007, 'Protected as EU PDO Murfatlar on 10 May 2007 (PDO-RO-A0624); amended specification approved by Regulation (EU) 2024/2042', RO_MUR),
        'history': (
            'Murfatlar occupies chalky limestone plateaus in Dobrogea between the Danube and the Black Sea coast inland from Constanța in south-eastern Romania. Protected as an EU PDO since 2007 with its ONVPV product specification updated under Regulation (EU) 2024/2042, its sunny maritime-continental climate ripens late-harvest and liqueur wines alongside dry Chardonnay, Pinot Gris, Cabernet Sauvignon and Fetească Neagră.',
            [(2007, 'Protected as an EU Protected Designation of Origin (PDO-RO-A0624, 10 May 2007)'),
             (2024, 'Amended DOC Murfatlar specification approved by Regulation (EU) 2024/2042')],
            [RO_MUR, EU_MUR],
        ),
        'search': ['Murfatlar', 'DOC Murfatlar', 'Dobrogea Murfatlar'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    y, note, s = x['year']
    d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
    if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
        d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in CEE6.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in CEE6.items():
        apply(rid, x)
    search_names()
    print(len(CEE6), 'regions')
