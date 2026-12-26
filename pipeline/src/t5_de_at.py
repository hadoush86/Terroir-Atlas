"""Tier 5, second list, group 6 (26 Dec 2026): nine wine areas of Germany and Austria.

Rheinhessen, Württemberg, Sachsen, Saale-Unstrut (Germany);
Weinviertel, Wien, Wagram, Traisental, Neusiedlersee (Austria).

Run after t5_france2.py, before build_curated.py. Safe to run again: every value is set, not appended.
All DWI, Weinbauverband, VDP, Austrian Wine, RIS and regional DAC pages cited here were read on 26 December 2026.
EU rule-book texts on these pages stay as they are; history, recognition/DAC years (and stale gap cleanup),
producers (Sachsen, Saale-Unstrut, Weinviertel, Wagram, Traisental, plus clarified notes for the other four)
and search names are set here.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}

DWI = 'Deutsches Weininstitut (Wines of Germany)'
DWI_EN = lambda path, title: S(f'https://www.winesofgermany.com/{path}', title, DWI)
DWI_DE = lambda path, title: S(f'https://www.deutscheweine.de/{path}', f'{title} (in German)', DWI)
WEING94 = S('https://www.gesetze-im-internet.de/weing_1994/BJNR146710994.html',
            'Weingesetz (WeinG 1994), § 3 Bestimmte Anbaugebiete (in German)',
            'Bundesministerium der Justiz (gesetze-im-internet.de)')

DWI_RH = DWI_EN('our-regions/growing-area/70/rheinhessen', 'Rheinhessen (growing area)')
DWI_GLOCK = DWI_EN('our-regions/highlight-of-wine-culture/366/niersteiner-gl%C3%B6ck', 'Niersteiner Glöck – Highlight of wine culture')
DWI_SILV = DWI_EN('our-wine/grape-varieties/grape-variety/108/silvaner', 'Silvaner (grape variety)')
DWI_MT = DWI_EN('our-wine/grape-varieties/grape-variety/104/m%C3%BCller-thurgau', 'Müller-Thurgau (grape variety)')
DWI_MT_SEM = DWI_DE('fileadmin/DWI/Seminare-KD/pdf/Seminarhandbuch.pdf', 'Seminarhandbuch Deutsche Weine')
DWI_WB = DWI_DE('rebsorte/110/wei%C3%9Fburgunder', 'Weißburgunder (Rebsorte)')
DWI_DF = DWI_DE('rebsorte/87/dornfelder', 'Dornfelder (Rebsorte)')

DWI_WU = DWI_DE('anbaugebiet/76/w%C3%BCrttemberg', 'Württemberg (Anbaugebiet)')
DWI_TROL = DWI_DE('rebsorte/96/trollinger', 'Trollinger (Rebsorte)')
DWI_LEMB = DWI_DE('rebsorte/89/lemberger', 'Lemberger (Rebsorte)')
WBV_WU = S('https://www.weinbauverband-wuerttemberg.de/seite/698095/geschichte.html',
           'Geschichte des Weinbauverbands Württemberg (in German)',
           'Weinbauverband Württemberg e.V.')

DWI_SA = DWI_EN('our-regions/growing-area/75/sachsen', 'Sachsen / Saxony (growing area)')
WBV_SA = S('https://www.weinbauverband-sachsen.de/firmen-branchen/weingueter/',
           'Sächsische Weingüter – Erzeugerbetriebe (in German)',
           'Weinbauverband Sachsen e.V.')

DWI_SU = DWI_EN('our-regions/growing-area/74/saale-unstrut', 'Saale-Unstrut (growing area)')
WBV_SU = S('https://www.weinbauverband-saale-unstrut.de/',
           'Weingüter und Qualitätsweinanbaugebiet Saale-Unstrut (in German)',
           'Weinbauverband Saale-Unstrut e.V.')
VDP_SSU = S('https://www.vdp.de/en/die-weine/die-vdpregionen/sachsen-saale-unstrut',
            'VDP.Sachsen / Saale-Unstrut',
            'VDP.Die Prädikatsweingüter')

RH_HIST = S('https://www.rheinhessen.de/staedte-entdecken',
            'Städte in Rheinhessen entdecken: Kultur, Wein und Geschichte (in German)',
            'Rheinhessen-Touristik GmbH', 'reliable')

AWMB = 'Österreich Wein Marketing (Austrian Wine Marketing Board)'
AW = lambda path, title: S(f'https://www.austrianwine.com/{path}', title, AWMB)
RIS = lambda n, name: S(f'https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer={n}',
                        f'DAC-Verordnung „{name}“, consolidated text (in German)',
                        'Rechtsinformationssystem des Bundes (RIS), Republic of Austria')

AW_WV = AW('our-wine/winegrowing-regions/niederoesterreich-lower-austria/weinviertel', 'Weinviertel (wine-growing region)')
AW_WI = AW('our-wine/winegrowing-regions/wien-vienna', 'Wien / Vienna (wine-growing region)')
AW_WG = AW('our-wine/winegrowing-regions/niederoesterreich-lower-austria/wagram', 'Wagram (wine-growing region)')
AW_TR = AW('our-wine/winegrowing-regions/niederoesterreich-lower-austria/traisental', 'Traisental (wine-growing region)')
AW_NS = AW('our-wine/winegrowing-regions/burgenland/neusiedlersee', 'Neusiedlersee (wine-growing region)')
AW_RV = AW('our-wine/grape-varieties/white-wine/roter-veltliner', 'Roter Veltliner (grape variety)')
AW_WR = AW('our-wine/grape-varieties/white-wine/welschriesling', 'Welschriesling (grape variety)')
AW_SU = S('https://www.oesterreichwein.at/fileadmin/user_upload/PDF/Broschueren/2021_06_SU_EN_web.pdf',
          'In Depth Austrian Wine (2021 brochure)', AWMB)

RIS_WV = RIS(20006693, 'Weinviertel')
RIS_WI = RIS(20008544, 'Wiener Gemischter Satz')
RIS_WG = RIS(20011803, 'Wagram')
RIS_TR = RIS(20010004, 'Traisental')
RIS_NS = RIS(20011293, 'Neusiedlersee')
RIS_NS12 = S('https://ris.bka.gv.at/eli/bgbl/II/2012/90',
             'DAC-Verordnung „Neusiedlersee“, BGBl. II Nr. 90/2012 (in German)',
             'Rechtsinformationssystem des Bundes (RIS), Republic of Austria')

WV_HIST = S('https://www.weinvierteldac.at/wein-im-weinviertel/schauplatz-weinviertel/geschichte-des-weinbaus/',
            'Entwicklung des Weinbaus im Weinviertel (in German)',
            'Regionales Weinkomitee Weinviertel (Weinviertel DAC)')
WV_DIR = S('https://www.weinvierteldac.at/weingueter/',
           'Weinviertel DAC Weingüter (in German)',
           'Regionales Weinkomitee Weinviertel (Weinviertel DAC)')
WG_DIR = S('https://www.donau.com/wagram/wagram-wein-winzerinnen',
           'WAGRAM WEIN Winzer:innen (in German)',
           'Donau Niederösterreich Tourismus GmbH / Region Wagram')
TR_DIR = S('https://www.mostviertel.at/traisental/traisentaler-winzerinnen',
           'Traisentaler Winzer:innen (in German)',
           'Weinstraße & Tourismus Traisental-Donau (traisentalwein.at)')

DE_AT = {
    'de-rheinhessen': {
        'history': ('The Romans planted vines along the left bank of the Rhine, and Germany’s oldest documented vineyard site — the Niersteiner Glöck — lies in Rheinhessen. After the Congress of Vienna the left-bank territory passed to the Grand Duchy of Hesse-Darmstadt in 1816, giving the province its name, before joining Rhineland-Palatinate in 1946. Today it is Germany’s largest wine-growing region, listed among the 13 quality regions under § 3 of the German Wine Act (Weingesetz 1994).',
                    [(1816, 'Territory becomes the province of Rheinhessen under Hesse-Darmstadt'),
                     (1946, 'Rheinhessen becomes part of Rhineland-Palatinate'),
                     (1973, 'EU wine register dates Rheinhessen PDO protection from 18 September')],
                    [DWI_RH, RH_HIST, WEING94]),
        'year': (None, 'No single national founding year is given in the checked sources: the region took the name Rheinhessen in 1816 and is listed among Germany’s 13 quality wine regions in § 3 of the German Wine Act (Weingesetz 1994). The EU register dates its protection from 18 September 1973.', [DWI_RH, WEING94]),
        'search': ['rhenish hesse'],
    },
    'de-wurttemberg': {
        'history': ('Vineyards along the Neckar and its tributaries have been cultivated for centuries, shaping a distinctive red-wine culture centred on Trollinger and Lemberger. In 1825, 22 founders in Stuttgart established the Gesellschaft für die Weinverbesserung in Württemberg (predecessor of the Weinbauverband Württemberg) to raise grape and wine quality, and in 1855 Neckarsulm formed Germany’s oldest documented winegrowers’ cooperative. Württemberg is listed among Germany’s 13 quality wine regions under § 3 of the German Wine Act (Weingesetz 1994).',
                    [(1825, 'Society for Wine Improvement in Württemberg founded in Stuttgart (23 January)'),
                     (1855, 'Neckarsulm establishes Germany’s oldest documented winegrowers’ cooperative'),
                     (1965, 'Association adopts the name Weinbauverband Württemberg e.V.'),
                     (1973, 'EU wine register dates Württemberg PDO protection from 18 September')],
                    [WBV_WU, DWI_WU, WEING94]),
        'year': (None, 'No single national founding year is given in the checked sources: the regional winegrowers’ association dates to 1825 and Württemberg is listed among Germany’s 13 quality wine regions in § 3 of the German Wine Act (Weingesetz 1994). The EU register dates its protection from 18 September 1973.', [WBV_WU, WEING94]),
        'search': ['wuerttemberg', 'wurttemberg', 'wurtemberg'],
    },
    'de-sachsen': {
        'history': ('Viticulture in Saxony’s upper Elbe valley around Meissen and Dresden has been documented for more than 800 years, with the earliest written record dating to 1161. Plantings peaked at around 5,000 hectares in the 17th century under court and church patronage, and the state-owned cellars at Schloss Wackerbarth in Radebeul date back to 1730. After German reunification, Sachsen entered the unified German Wine Act (§ 3 Weingesetz 1994) as one of Germany’s 13 quality wine-growing regions, and private estates rebuilt alongside the Meissen cooperative.',
                    [(1161, 'First written record of viticulture in Saxony'),
                     (1730, 'Schloss Wackerbarth founded in Radebeul'),
                     (1994, 'Sachsen listed among Germany’s 13 quality wine regions in § 3 Weingesetz'),
                     (1996, 'EU wine register dates Sachsen PDO protection from 15 November')],
                    [DWI_SA, VDP_SSU, WEING94]),
        'year': (None, 'No single national founding year is given in the checked sources: viticulture is documented since 1161 and Sachsen is listed among Germany’s 13 quality wine regions in § 3 of the German Wine Act (Weingesetz 1994). The EU register dates its protection from 15 November 1996.', [DWI_SA, WEING94]),
        'search': ['saxony', 'sachsische weinstrasse'],
    },
    'de-saale-unstrut': {
        'history': ('Viticulture along the Saale and Unstrut rivers was first documented in the year 998, giving Germany’s northernmost quality wine region more than a thousand years of terraced stone-wall vineyards and monastic heritage, including the 12th-century Kloster Pforta estate. After German reunification, Saale-Unstrut was included among Germany’s 13 quality wine-growing regions in § 3 of the German Wine Act (Weingesetz 1994), and its first estates joined the VDP in 1996.',
                    [(998, 'First written record of viticulture along the Saale and Unstrut'),
                     (1994, 'Saale-Unstrut listed among Germany’s 13 quality wine regions in § 3 Weingesetz'),
                     (1996, 'EU wine register dates Saale-Unstrut PDO protection from 15 November')],
                    [DWI_SU, VDP_SSU, WEING94]),
        'year': (None, 'No single national founding year is given in the checked sources: viticulture is documented since 998 and Saale-Unstrut is listed among Germany’s 13 quality wine regions in § 3 of the German Wine Act (Weingesetz 1994). The EU register dates its protection from 15 November 1996.', [DWI_SU, WEING94]),
        'search': ['saale unstrut'],
    },
    'at-weinviertel': {
        'history': ('Austria’s oldest preserved grape pips were unearthed in the Weinviertel, and extensive historic cellar lanes and underground town cellars (such as those beneath Retz) testify to centuries of wine trade. Phylloxera reached the Weinviertel in 1882 at Langenzersdorf and Stammersdorf before vineyards were replanted on grafted rootstocks. With the 2002 vintage (released in 2003), Weinviertel DAC for peppery Grüner Veltliner became Austria’s very first Districtus Austriae Controllatus (DAC), joined by Reserve from the 2009 vintage and Große Reserve from 2020.',
                    [(1882, 'Phylloxera first recorded in the Weinviertel'),
                     (2002, 'Weinviertel DAC becomes Austria’s first DAC (from the 2002 vintage, released 2003)'),
                     (2009, 'Weinviertel DAC Reserve category introduced'),
                     (2020, 'Weinviertel DAC Große Reserve category added')],
                    [AW_WV, WV_HIST, RIS_WV]),
        'year': (2002, 'Weinviertel DAC became Austria’s first DAC from the 2002 vintage (released in 2003); the current consolidated decree is BGBl. II Nr. 58/2010 (amended 2020). The EU register dates Weinviertel’s protection from 15 November 1996.', [AW_WV, RIS_WV]),
        'search': ['weinviertel dac'],
    },
    'at-wien': {
        'history': ('Vines grew inside Vienna’s city walls until the late Middle Ages and remain a living economic and green-belt fixture across the capital’s outer districts today, protected by a Viennese state law requiring existing vineyards to stay under vine. Traditional field-blend white wine — Wiener Gemischter Satz — was added to Slow Food’s Ark of Taste in 2008 and gained DAC status from the 2013 vintage. In 2019 Vienna’s Heuriger wine-tavern culture was inscribed on Austria’s list of UNESCO intangible cultural heritage.',
                    [(2008, 'Wiener Gemischter Satz enters Slow Food’s Ark of Taste'),
                     (2013, 'Wiener Gemischter Satz gains Austrian DAC status'),
                     (2019, 'Viennese Heuriger wine-tavern culture inscribed on Austria’s UNESCO intangible cultural heritage list')],
                    [AW_WI, RIS_WI]),
        'year': (None, 'No single founding year is given for the city-state wine region of Wien. Its regional DAC — Wiener Gemischter Satz DAC — was established from the 2013 vintage (consolidated RIS 20008544). The EU register dates Wien’s protection from 15 November 1996.', [AW_WI, RIS_WI]),
        'search': ['vienna', 'vienna wine', 'wiener wein'],
    },
    'at-wagram': {
        'history': ('Viticulture spans both banks of the Danube here, including the historic Klosterneuburg Abbey and the Federal College for Viticulture, Oenology and Fruit Growing founded in Klosterneuburg in 1860 — the world’s first school of viticulture. Formerly called Donauland, the wine-growing region was renamed Wagram in 2007 after the sweeping glacial loess terrace north of the Danube. Wagram DAC was established by federal decree in 2022 (BGBl. II Nr. 30/2022), applying from the 2021 vintage across a three-tier origin pyramid.',
                    [(1860, 'World’s first school of viticulture founded in Klosterneuburg'),
                     (2007, 'Wine-growing region renamed from Donauland to Wagram'),
                     (2022, 'Wagram DAC decree enacted (BGBl. II Nr. 30/2022, from the 2021 vintage)')],
                    [AW_WG, AW_SU, RIS_WG]),
        'year': (2022, 'The year of the Wagram DAC decree (BGBl. II Nr. 30/2022, applying from the 2021 vintage). The region was renamed from Donauland to Wagram in 2007; the EU register dates its protection from 1 August 2009.', [RIS_WG, AW_WG]),
        'search': ['wagram dac', 'donauland'],
    },
    'at-traisental': {
        'history': ('Early Bronze Age grape seeds discovered in the Traisen valley show viticulture here long before Roman times, alongside historic wine towns such as Traismauer and Herzogenburg. As a distinct Austrian wine-growing region, however, Traisental is one of the youngest — established in its present form in 1995. From the 2006 vintage, Grüner Veltliner and Riesling were recognised under Traisental DAC, the first Austrian DAC built around two grape varieties.',
                    [(1995, 'Traisental established as an independent Austrian wine-growing region'),
                     (2006, 'Traisental DAC takes effect from the 2006 vintage (Grüner Veltliner and Riesling)'),
                     (2017, 'Consolidated Traisental DAC decree enacted (BGBl. II Nr. 273/2017)')],
                    [AW_TR, RIS_TR]),
        'year': (2006, 'Traisental DAC has applied since the 2006 vintage (current consolidated decree BGBl. II Nr. 273/2017); the wine-growing region itself was established in 1995. The EU register dates its protection from 15 November 1996.', [AW_TR, RIS_TR]),
        'search': ['traisental dac'],
    },
    'at-neusiedlersee': {
        'history': ('Vineyards on the eastern side of Lake Neusiedl — Central Europe’s largest steppe lake — have long produced both generous Pannonian reds around Gols and botrytised sweet Prädikatsweine among the shallow salt lakes (Zicklacken) of the Seewinkel. Neusiedlersee DAC was enacted by decree on 28 March 2012 (BGBl. II Nr. 90/2012, applying from the 2011 vintage) for dry Zweigelt reds and Reserve wines. Under the revised 2020 decree (BGBl. II Nr. 431/2020), the region’s fruity-sweet and nobly sweet white Prädikatsweine also gained Neusiedlersee DAC status.',
                    [(2012, 'First Neusiedlersee DAC decree promulgated (28 March, BGBl. II Nr. 90/2012, from the 2011 vintage)'),
                     (2020, 'Revised decree (BGBl. II Nr. 431/2020) adds fruity-sweet and nobly sweet whites to Neusiedlersee DAC')],
                    [AW_NS, RIS_NS12, RIS_NS]),
        'year': (2012, 'The first Neusiedlersee DAC decree was promulgated on 28 March 2012 (BGBl. II Nr. 90/2012, applying from the 2011 vintage); BGBl. II Nr. 431/2020 added sweet white Prädikatsweine. The EU register dates Neusiedlersee’s protection from 15 November 1996.', [RIS_NS12, RIS_NS]),
        'search': ['neusiedlersee dac', 'neusiedler see', 'seewinkel'],
    },
}

# Verified official producer lists for the five Group 6 regions that had none
PRODUCERS = {
    'de-sachsen': (
        ['Schloss Wackerbarth', 'Gut Pesterwitz', 'Weingut Schloss Proschwitz – Prinz zur Lippe',
         'Weingut Karl Friedrich Aust', 'Sächsische Winzergenossenschaft Meißen', 'Weingut Hoflößnitz',
         'Königlicher Pillnitzer Weinberg', 'Weinbau Frédéric Fourré', 'Weingut Jan Ulrich',
         'Weingut Ricco Hänsch', 'Weingut DREI HERREN', 'Weingut Steffen Loose', 'Weingut Ulf Große',
         'Weingut Lehmann', 'Weingut Hanke', 'Weingut Schuh', 'Weingut Haus Steinbach',
         'Weinküfermeister & Winzer Stefan Bönsch', 'Weingut Dupont de Ligonnès',
         'Weingut Steffen Schabehorn', 'Weinbau Fehrmann', 'Weingut Henke', 'Weingut Fliegenwedel',
         'Cambium Compagnie', 'Weinhof Günther Niederlommatzsch', 'Weinbau Donath', 'Winzer Ronny Beier',
         'Weingut Herrenberg', 'Weinbau & Pension Keydel', 'Weinbau Andreas Kretschko',
         'Winzer Karsten Lindhardt', 'Weingut Mariaberg', 'Weinmanufaktur am Mariaberg', 'Weingut Matyas',
         'Weinhandwerk Meissen GmbH & Co. KG', 'Weinbau Lutz Müller', 'Winzerhof „Im Waldacker“ Niederau',
         'Winzerei Paradiesberg', 'Retzschgut', 'Weingut Vincenz Richter', 'Winzerhof Rößler',
         'Winzerhof Sauer 01326', 'Weingut Wellhöfer', 'Weinbau Wolfgang Winn'],
        WBV_SA,
        'All 44 wineries listed across the two pages of the undated member directory of the Weinbauverband Sachsen e.V. (read in December 2026).',
        {},
    ),
    'de-saale-unstrut': (
        ['Winzervereinigung Freyburg', 'Thüringer Weingut Bad Sulza', 'Rotkäppchen Sektkellerei',
         'Landesweingut Kloster Pforta', 'Obstproduktion Höhnstedt', 'Weingut Herzer', 'Weingut Dr. Hage',
         'Weingut Klaus Böhme', 'Weingut Deckert', 'Weingut Pawis', 'Wein- & Sektgut Hubertus Triebe',
         'Weingut Zahn', 'Weingut Thürkind', 'Weingut Frölich-Hake', 'Winzerhof Gussek',
         'Weinbau am Geiseltalsee', 'Weingut Seeliger', 'Weinbau Dr. Lindicke', 'Weingut Born',
         'Weingut Schulze', 'Weingut Hey', 'Weingut der Vereinigten Kirchen- und Klosterkammer'],
        WBV_SU,
        'All 22 wineries of 5 hectares and above listed on the undated member directory of the Weinbauverband Saale-Unstrut e.V. (read in December 2026); the directory also lists smaller estates under 5 hectares.',
        {},
    ),
    'at-weinviertel': (
        ['10er Vock', '20ers Winzerei & Buschenschank', 'Aas Veronika', 'Achter', 'Ackerl',
         'Aichenbergkellerei', 'Aigner (Burgschleinitz)', 'Aigner Franz', 'Aigner-Weinlinger',
         'Alex Nebenführ', 'Alexander Minnich', 'Alfred Fischer GmbH'],
        WV_DIR,
        'The first twelve Weinviertel DAC estates from page 1 of the undated alphabetical directory of the Regionales Weinkomitee Weinviertel (read in December 2026); the full directory lists more than 700 estates.',
        {'10er Vock': 'https://www.weingut10er-vock.at/', '20ers Winzerei & Buschenschank': 'https://www.20ers.at/',
         'Alex Nebenführ': 'https://www.nebenfuehr.com/', 'Alexander Minnich': 'https://www.weinbauminnich.at/',
         'Alfred Fischer GmbH': 'https://www.alfredfischer.at/'},
    ),
    'at-wagram': (
        ['Bio Weingut Friesenhengst', 'BIO Weingut Urbanihof', 'Bio-Weingut Mehofer - Neudeggerhof',
         'Biowein Lenhart', 'Bioweinbau Peter Paradeiser', 'Weingut Arkadenhof Hausdorf',
         'Bioweingut Söllner', 'Buschenschank Lepoldkeller – Fam. Zehetner',
         'Familie Bauer - Bioweingut & Gästehaus', 'Familienweingut Hummel',
         'Familienweingut Wimmer-Czerny', 'Gasthaus u. Weinbau Ludwig Ehn'],
        WG_DIR,
        'The first twelve wineries from page 1 of the undated Wagram Wein directory (Donau Niederösterreich / Region Wagram, read in December 2026); the full directory lists more than 130 wineries.',
        {},
    ),
    'at-traisental': (
        ['Weinbau Gramer', 'Weinhof Siedler', 'Weinbau Julian Winter', 'Weingut Brachmann',
         'Winzerhof Markus Müller', 'Weinbau Sandbichler Franz u. Gabriele', 'Weingut Siegfried Resch',
         'Resch Thomas', 'Weinbau Holzer', 'Heurigenhof Marschall', 'Weinbau und Heuriger Familie Ötl',
         'Viktor-Wein, Weingut Viktor Hinteregger'],
        TR_DIR,
        'The first twelve wineries from page 1 of the undated Traisentaler Winzer:innen directory (Weinstraße & Tourismus Traisental-Donau / traisentalwein.at, read in December 2026); the full directory lists more than 80 wineries.',
        {},
    ),
}

# Existing official-sourced short lists: clarify source and year/undated status
SHORT = {
    'de-rheinhessen': 'A selection of five estates from the undated VDP.Rheinhessen member directory (Verband Deutscher Prädikatsweingüter, read in December 2026). This is a small part of Rheinhessen’s producers.',
    'de-wurttemberg': 'A selection of five estates from the undated VDP.Württemberg member directory (Verband Deutscher Prädikatsweingüter, read in December 2026). This is a small part of Württemberg’s producers.',
    'at-wien': 'A selection of five Viennese estates listed by Österreich Wein Marketing (Austrian Wine): two from the undated Austrian Wine winery directory, two from the 2019 ASI World Sommelier Contest booklet, and one from the 2020 Vinexpo Paris exhibitor catalogue.',
    'at-neusiedlersee': 'A selection of five estates from Österreich Wein Marketing’s 2019 ASI World Sommelier Contest booklet (“Addresses of Wineries”). This is a small part of the region’s producers.',
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    y, note, srcs = x['year']
    if y is not None:
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': srcs, 'note': note}
    else:
        d['classification']['year_created'] = {'value': None, 'sources': srcs, 'note': note}
    if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
        d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def wines_and_producers():
    ix = load('data/web/wines.json')
    for rid, (names, src, note, webs) in PRODUCERS.items():
        assert len(names) == len(set(names)), rid
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        old = {e['name']: e for e in (w.get('producers') or {}).get('list', [])}
        s = {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}
        w['producers'] = {
            'list': [{'name': n, 'website': webs.get(n) or old.get(n, {}).get('website'), 'photo': old.get(n, {}).get('photo'), 'source': s} for n in names],
            'selection_note': note, 'note': None,
        }
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')
        ix[rid] = {**ix.get(rid, {'s': 0}), 'p': len(names)}

    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')

    (ROOT / 'data/web/wines.json').write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in DE_AT.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in DE_AT.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(DE_AT), 'regions')
