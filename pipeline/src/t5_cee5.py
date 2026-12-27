"""Tier 5, fifth list, group 25 (27 Dec 2026): nine Central & Eastern European PDO/DAC/VOC/OEM/ZOP/ZOI appellations (473 curated total).

Austria (2): Eisenberg DAC, Vulkanland Steiermark DAC.
Hungary (2): Nagy-Somló OEM, Balatonfüred-Csopak OEM.
Slovenia (2): Slovenska Istra ZOP, Štajerska Slovenija ZOP.
Czech Republic (1): Znojmo (VOC Znojmo).
Slovakia (1): Vinohradnícka oblasť Tokaj.
Croatia (1): Plešivica ZOI.

Run after t5_iberia5.py, before build_curated.py. Safe to run again: every value is set, not appended.
All RIS, Hungarian Ministry of Agriculture (NJT/kormany.hu), GOV.SI, VOC Znojmo/eAGRI, Slov-Lex,
Croatian Ministry of Agriculture/Narodne novine and EU eAmbrosia records cited here were read on 27 December 2026.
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

RIS_EIS = S(
    'https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20012292',
    'DAC-Verordnung „Eisenberg“ (BGBl. II Nr. 57/2010; revised 2023, Gesetzesnummer 20012292)',
    'Rechtsinformationssystem des Bundes (RIS), Austria'
)
EU_EIS = EAMB('PDO-AT-A0215', 'Eisenberg')

RIS_VUL = S(
    'https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20010439',
    'DAC-Verordnung „Vulkanland Steiermark“ (BGBl. II Nr. 184/2018; Gesetzesnummer 20010439)',
    'Rechtsinformationssystem des Bundes (RIS), Austria'
)
EU_VUL = EAMB('PDO-AT-A0226', 'Vulkanland Steiermark')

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
EU_NSO = EAMB('PDO-HU-A1501', 'Nagy-Somló')
EU_BCS = EAMB('PDO-HU-A1516', 'Balatonfüred-Csopak')

SI_GOV = S(
    'https://www.gov.si/teme/kakovost-in-oznacevanje-vina/',
    'Kakovost in označevanje vina: ZOP Product Specifications (in Slovenian)',
    'Ministrstvo za kmetijstvo, gozdarstvo in prehrano (GOV.SI), Slovenia'
)
EU_IST = EAMB('PDO-SI-A0609', 'Slovenska Istra')
EU_STA = EAMB('PDO-SI-A0639', 'Štajerska Slovenija')

CZ_VOC = S(
    'https://www.vocznojmo.cz/',
    'VOC Znojmo: Czech Republic’s first appellation system (in Czech)',
    'VOC Znojmo, z.s. (official appellation association)'
)
CZ_AGR = S(
    'https://eagri.cz/public/app/rvpub/home.startup',
    'Registr vinic / VOC Znojmo registry (in Czech)',
    'Ministerstvo zemědělství (Ministry of Agriculture, Czech Republic)'
)
EU_ZNO = EAMB('PDO-CZ-A1086', 'Znojmo')

SK_SLX = S(
    'https://www.slov-lex.sk/ezbierky/pravne-predpisy/SK/ZZ/2009/313/',
    'Zákon č. 313/2009 Z. z. o vinohradníctve a vinárstve: Vinohradnícka oblasť Tokaj (in Slovak)',
    'Slov-Lex, Ministry of Justice of the Slovak Republic'
)
SK_DEC = S(
    'https://www.slov-lex.sk/ezbierky/pravne-predpisy/SK/ZZ/2005/237/20070315',
    'Vyhláška č. 237/2005 Z. z.: Vinohradnícka oblasť Tokaj municipalities (in Slovak)',
    'Slov-Lex, Ministry of Justice of the Slovak Republic'
)
EU_SKT = EAMB('PDO-SK-A0120', 'Vinohradnícka oblasť Tokaj')

HR_AGR = S(
    'https://poljoprivreda.gov.hr/istaknute-teme/hrana-111/oznake-kvalitete/oznake-izvornosti-vina/229',
    'Oznake izvornosti vina: Plešivica ZOI (in Croatian)',
    'Ministarstvo poljoprivrede (Ministry of Agriculture, Croatia)'
)
HR_NN = S(
    'https://narodne-novine.nn.hr/clanci/sluzbeni/2010_12_141_3583.html',
    'Pravilnik o zaštićenim oznakama izvornosti i zaštićenim oznakama zemljopisnog podrijetla vina (NN 141/2010)',
    'Narodne novine, Republic of Croatia'
)
EU_PLE = EAMB('PDO-HR-A1654', 'Plešivica')

CEE5 = {
    'at-eisenberg': {
        'year': (2010, 'Eisenberg DAC established by BGBl. II Nr. 57/2010 (from the 2009 vintage; updated 2023 to include Welschriesling)', RIS_EIS),
        'history': (
            'Eisenberg is Austria’s southernmost Burgenland DAC, stretching along steep iron-rich green-schist and clay slopes facing the Hungarian border around Eisenberg an der Pinka, Deutsch Schützen, Rechnitz and Kohfidisch. Established as a Blaufränkisch DAC in 2010 (from the 2009 vintage), the 2023 revision added Welschriesling for Ortswein and Riedenwein.',
            [(2010, 'Eisenberg DAC established by Federal Ordinance BGBl. II Nr. 57/2010 (from vintage 2009)'),
             (2011, 'Registered as an EU Protected Designation of Origin (PDO-AT-A0215)'),
             (2023, 'Revised DAC ordinance (Gesetzesnummer 20012292) added Welschriesling alongside Blaufränkisch')],
            [RIS_EIS, EU_EIS],
        ),
        'search': ['Eisenberg', 'Eisenberg DAC', 'Südburgenland Eisenberg'],
    },
    'at-vulkanland-steiermark': {
        'year': (2018, 'Vulkanland Steiermark DAC established by BGBl. II Nr. 184/2018 (from the 2018 vintage)', RIS_VUL),
        'history': (
            'Vulkanland Steiermark (formerly Südoststeiermark) occupies the hilly volcanic cones of south-eastern Styria around Riegersburg, Klöch, Kapfenstein, Straden and St. Anna am Aigen, where basalt and volcanic tuff meet Pannonian warmth. Established as a three-tier DAC (Gebietswein, Ortswein, Riedenwein) in 2018.',
            [(1996, 'Registered as an EU Protected Designation of Origin (PDO-AT-A0226)'),
             (2018, 'Vulkanland Steiermark DAC established by BGBl. II Nr. 184/2018 (from vintage 2018)')],
            [RIS_VUL, EU_VUL],
        ),
        'search': ['Vulkanland Steiermark', 'Vulkanland Steiermark DAC', 'Südoststeiermark'],
    },
    'hu-nagy-somlo': {
        'year': (2007, 'Protected as EU PDO Nagy-Somló on 10 May 2007 (PDO-HU-A1501); regulated under Hungarian FVM Decree 127/2009', HU_NJT),
        'history': (
            'Nagy-Somló encompasses the wider volcanic basalt-butte wine district of western Transdanubia—centred on Somló Hill alongside the neighbouring volcanic hills of Kissomlyó and Ság. Protected as an EU PDO since 2007, it produces mineral, high-acid whites from Juhfark, Olaszrizling, Furmint and Hárslevelű.',
            [(2007, 'Protected as an EU Protected Designation of Origin (PDO-HU-A1501)'),
             (2009, 'Wine district boundaries codified under Hungarian FVM Decree 127/2009')],
            [HU_OEM, HU_NJT, EU_NSO],
        ),
        'search': ['Nagy-Somló', 'Nagy-Somlo', 'Nagy-Somlói', 'Somló Hill'],
    },
    'hu-balatonfured-csopak': {
        'year': (2006, 'Protected as EU PDO Balatonfüred-Csopak on 17 February 2006 (PDO-HU-A1516); regulated under Hungarian FVM Decree 127/2009', HU_NJT),
        'history': (
            'Balatonfüred-Csopak occupies the sunny northern shore of Lake Balaton, where Permian red sandstone, Triassic limestone and dolomite slopes benefit from lake-reflected warmth. Protected as an EU PDO since 2006, it is Hungary’s benchmark northern-Balaton district for dry, mineral Olaszrizling (Welschriesling).',
            [(2006, 'Protected as an EU Protected Designation of Origin (PDO-HU-A1516)'),
             (2009, 'Wine district boundaries codified under Hungarian FVM Decree 127/2009')],
            [HU_OEM, HU_NJT, EU_BCS],
        ),
        'search': ['Balatonfüred-Csopak', 'Balatonfured-Csopak', 'Csopak', 'Balatonfüred'],
    },
    'si-slovenska-istra': {
        'year': (2009, 'Protected as EU PDO / Slovenian ZOP Slovenska Istra on 8 August 2009 (PDO-SI-A0609)', SI_GOV),
        'history': (
            'Slovenska Istra is Slovenia’s coastal Adriatic wine district in Primorska, covering flysch marl and sandstone hills behind Koper, Izola and Piran. Protected as an EU PDO (ZOP) since 2009, it centres on Refošk (Refosco dal Peduncolo Rosso) reds and Malvazija (Malvasia Istriana) whites.',
            [(2009, 'Protected as an EU Protected Designation of Origin / ZOP (PDO-SI-A0609)')],
            [SI_GOV, EU_IST],
        ),
        'search': ['Slovenska Istra', 'Slovenian Istria', 'Istra Slovenia'],
    },
    'si-stajerska-slovenija': {
        'year': (2009, 'Protected as EU PDO / Slovenian ZOP Štajerska Slovenija on 8 August 2009 (PDO-SI-A0639)', SI_GOV),
        'history': (
            'Štajerska Slovenija is Slovenia’s largest wine district, spanning the steep marl-and-sandstone hills of Podravje across Maribor, Jeruzalem-Ljutomer, Radgona-Kapela and Haloze along the Austrian border. Protected as an EU PDO (ZOP) since 2009, it specialises in crisp aromatic whites and traditional-method sparkling wines.',
            [(2009, 'Protected as an EU Protected Designation of Origin / ZOP (PDO-SI-A0639)')],
            [SI_GOV, EU_STA],
        ),
        'search': ['Štajerska Slovenija', 'Stajerska Slovenija', 'Slovenian Styria', 'Jeruzalem'],
    },
    'cz-znojmo': {
        'year': (2009, 'VOC Znojmo approved in 2009 as the Czech Republic’s first appellation system (EU PDO-CZ-A1086 registered 2011)', CZ_VOC),
        'history': (
            'Znojmo sits in south-western Moravia along the Dyje (Thaya) river immediately north of Austria’s Weinviertel, where granitic and gneiss bedrock meets cool Bohemian-Moravian Highlands winds. Approved in 2009 as VOC Znojmo—the Czech Republic’s first origin-certified appellation—it focuses strictly on Sauvignon Blanc, Riesling and Grüner Veltliner.',
            [(2009, 'VOC Znojmo approved as the Czech Republic’s first appellation system'),
             (2011, 'Registered as an EU Protected Designation of Origin (PDO-CZ-A1086)')],
            [CZ_VOC, CZ_AGR, EU_ZNO],
        ),
        'search': ['Znojmo', 'VOC Znojmo', 'Znojemská'],
    },
    'sk-vinohradnicka-oblast-tokaj': {
        'year': (2005, 'Demarcated in Slovakia by Decree 237/2005 Z. z. (and Wine Act 313/2009 Z. z.); EU PDO-SK-A0120 registered 2006', SK_DEC),
        'history': (
            'Vinohradnícka oblasť Tokaj is the Slovak northern section of the historical cross-border Tokaj volcanic region, covering seven demarcated municipalities (Bara, Čerhov, Černochov, Malá Tŕňa, Slovenské Nové Mesto, Veľká Tŕňa and Viničky) in eastern Slovakia. Regulated under Slovak Decree 237/2005 and Act 313/2009 for Furmint, Lipovina (Hárslevelű) and Muškát žltý.',
            [(2005, 'Seven Tokaj municipalities demarcated under Slovak Decree 237/2005 Z. z.'),
             (2006, 'Registered as an EU Protected Designation of Origin (PDO-SK-A0120)'),
             (2009, 'Codified in Slovak Viticulture and Winemaking Act 313/2009 Z. z.')],
            [SK_DEC, SK_SLX, EU_SKT],
        ),
        'search': ['Vinohradnícka oblasť Tokaj', 'Slovak Tokaj', 'Tokaj Slovakia'],
    },
    'hr-plesivica': {
        'year': (2010, 'Listed as Croatian ZOI Plešivica under Pravilnik NN 141/2010 (EU PDO-HR-A1654 upon accession on 1 July 2013)', HR_NN),
        'history': (
            'Plešivica lies on the steep southern amphitheatre slopes of the Samobor Hills southwest of Zagreb in Uplands Croatia (Središnja bregovita Hrvatska). Recognised as a Croatian ZOI in 2010 and EU PDO on Croatia’s 2013 accession, its cool limestone-marl hillsides anchor traditional-method sparkling wines, Riesling, Pinot Noir and amphora-macerated whites.',
            [(2010, 'Plešivica listed as Croatian ZOI under Pravilnik NN 141/2010'),
             (2013, 'Protected as an EU Protected Designation of Origin (PDO-HR-A1654)')],
            [HR_NN, HR_AGR, EU_PLE],
        ),
        'search': ['Plešivica', 'Plesivica', 'Plešivica ZOI'],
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
    for rid, x in CEE5.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in CEE5.items():
        apply(rid, x)
    search_names()
    print(len(CEE5), 'regions')
