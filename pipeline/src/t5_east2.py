"""Tier 5, second list, group 7 (26 Dec 2026): nine wine areas across Georgia, Greece, Hungary, Slovenia and Croatia.

Tsinandali, Mukuzani, Kindzmarauli (Georgia); Samos, Mantineia (Greece);
Somló, Szekszárd (Hungary); Vipavska dolina / Vipava (Slovenia); Dingač (Croatia).

Run after t5_de_at.py, before build_curated.py. Safe to run again: every value is set, not appended.
All National Wine Agency of Georgia, UK GI, Wines of Greece, Wines of Hungary (bor.hu), GOV.SI,
Ministry of Agriculture of Croatia, eAmbrosia and Udruženje Vino Dalmacije pages cited here were read on
25–26 December 2026. Existing EU rule-book texts and Georgian styles (managed by ge_styles.py) stay as they are;
history, recognition years (and stale gap cleanup), producers (Kindzmarauli, Samos, Mantineia, Dingač, plus
clarified source/date notes on the other five) and search names are set here.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}

NWA = 'National Wine Agency of Georgia (LEPL, Ministry of Environmental Protection and Agriculture)'
UKGI = 'Department for Environment, Food & Rural Affairs (UK GI register); Open Government Licence v3.0'
NWA_TS = S('https://wine.gov.ge/En/Wine/18', 'Appellation of origin specification: Tsinandali', NWA)
NWA_MK = S('https://wine.gov.ge/En/Wine/11', 'Appellation of origin specification: Mukuzani', NWA)
NWA_KZ = S('https://wine.gov.ge/En/Wine/16', 'Appellation of origin specification: Kindzmarauli', NWA)
NWA_DIR = S('https://wine.gov.ge/Ge/WineCompaniesAndWineries?page=1&pageSize=400',
            'ღვინის კომპანიები და მარნები (Wine companies and wineries register)',
            'National Wine Agency of Georgia (LEPL)')
UKGI_TS = S('https://www.gov.uk/protected-food-drink-names/cinandali-tsinandali',
            'წინანდალი Tsinandali: UK protected wine name and product specification', UKGI)
UKGI_MK = S('https://www.gov.uk/protected-food-drink-names/mukuzani-mukuzani',
            'მუკუზანი Mukuzani: UK protected wine name and product specification', UKGI)
UKGI_KZ = S('https://www.gov.uk/protected-food-drink-names/kinzmarauli-kindzmarauli',
            'ქინძმარაული Kindzmarauli: UK protected wine name and product specification', UKGI)

WOG = 'Wines of Greece (National Interprofessional Organization of Vine and Wine, EDOAO)'
WOG_P = lambda path, title: S(f'https://winesofgreece.org/{path}', title, WOG)
WOG_SAMOS = WOG_P('pdo/pdo-samos/', 'PDO Samos (ΠΟΠ Σάμος)')
WOG_SAMOS_ART = WOG_P('articles/samos/', 'Samos (regional article)')
WOG_MUSCAT = WOG_P('varieties/white-muscat/', 'White Muscat (variety)')
WOG_MANT = WOG_P('pdo/pdo-mantinia/', 'PDO Mantinia (ΠΟΠ Μαντινεία)')
WOG_MOSCH = WOG_P('varieties/moschofilero/', 'Moschofilero (variety)')
WOG_EOSS = WOG_P('wineries/union-of-vinicultural-cooperatives-of-samos-eoss/', 'Union of Vinicultural Cooperatives of Samos (EOSS)')
WOG_TSELEPOS = WOG_P('wineries/domaine-tselepos/', 'Domaine Tselepos')
WOG_BOUTARI_M = WOG_P('wineries/boutari-mantinia-domaine-4epoches/', 'Boutari (Mantinia) – Domaine 4Epoches')
WOG_GWC_M = WOG_P('wineries/greek-wine-cellars-mantinia/', 'Greek Wine Cellars (Mantinia)')
WOG_SPIRO = WOG_P('wineries/domaine-spiropoulos-nemea/', 'Domaine Spiropoulos')
WOG_SEMELI = WOG_P('wineries/semeli/', 'Semeli')

BOR_PUB = 'Wines of Hungary (bor.hu, Magyar Bor)'
BOR_SOMLO = S('https://bor.hu/en/somloi-wine-district/', 'Somlói Wine district', BOR_PUB)
BOR_SZEKSZARD = S('https://bor.hu/en/szekszardi-wine-district/', 'Szekszárdi Wine district', BOR_PUB)

SI_GOV = S('https://www.gov.si/teme/vinogradnistvo-in-vinarstvo/',
           'Vinogradništvo in vinarstvo (Viticulture and winemaking, in Slovenian)',
           'Ministry of Agriculture, Forestry and Food of the Republic of Slovenia (GOV.SI)')
SI_GOV_Q = S('https://www.gov.si/teme/kakovost-in-oznacevanje-vina/',
             'Kakovost in označevanje vina (Wine quality and labelling, in Slovenian)',
             'Ministry of Agriculture, Forestry and Food of the Republic of Slovenia (GOV.SI)')
EU_VIPAVA = S('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/11503',
              'Vipavska dolina: EU PDO single document PDO-SI-A0448 (in Slovenian)',
              'Ministry of Agriculture, Forestry and Food of Slovenia, via European Commission eAmbrosia')

HR_SPEC = S('https://poljoprivreda.gov.hr/UserDocsImages/dokumenti/hrana/zastita_oznaka_izvrsnosti_vina/na_razini_EU/Dingac.pdf',
            'Specifikacija proizvoda ZOI „Dingač“ (in Croatian)',
            'Ministry of Agriculture of the Republic of Croatia (poljoprivreda.gov.hr)')
EU_DINGAC = S('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/27841',
              'Dingač: EU PDO product specification PDO-HR-A1649 (in Croatian)',
              'Ministry of Agriculture of Croatia, via European Commission eAmbrosia')
HR_VD = S('https://vinodalmacije.com/nasi-clanovi/',
          'Naši članovi (Member wineries directory, in Croatian)',
          'Udruženje Vino Dalmacije (Dalmatian Winemakers Association)')
HR_HGK = S('https://hgk.hr/na-inauguraciji-novog-americkog-predsjednika-tocit-ce-se-prvo-hrvatsko-zasticeno-vino-dingac',
           'Prvo hrvatsko zaštićeno vino Dingač (in Croatian)',
           'Croatian Chamber of Economy (HGK)')

EAST2 = {
    'ge-tsinandali': {
        'history': ('On the right bank of the Alazani in Kakheti’s Telavi district, classic European-style dry white wine was pioneered in the 1880s at the estate cellars of Prince Alexander Chavchavadze in Tsinandali, earning top ratings at the 1892 Chicago exhibition. A viticulture school opened in Tsinandali in 1897. Registered by Sakpatenti as Georgian Appellation of Origin No. 3 on 30 August 2005, Tsinandali today covers both its renowned dry white blend (Rkatsiteli with up to 15% Mtsvane Kakhuri) and dry red Saperavi.',
                    [(1892, 'Tsinandali wines earn top ratings at the Chicago exhibition'),
                     (1897, 'Viticulture school opens in Tsinandali'),
                     (2005, 'Registered as Georgian Appellation of Origin No. 3 (30 August)')],
                    [NWA_TS, UKGI_TS]),
        'year': (2005, 'Year of registration as Georgian Appellation of Origin No. 3 by Sakpatenti (30 August 2005).', [NWA_TS, UKGI_TS]),
        'search': ['tsinandali', 'cinandali'],
    },
    'ge-mukuzani': {
        'history': ('Produced in the Alazani valley of Kakheti since 1888, Mukuzani became Georgia’s benchmark dry red wine made solely from Saperavi. According to the National Wine Agency’s product specification, Mukuzani won 13 medals at international competitions up to 1990. It was registered by Sakpatenti as Georgian Appellation of Origin No. 2 on 30 August 2005.',
                    [(1888, 'Production of Mukuzani dry red wine begins'),
                     (2005, 'Registered as Georgian Appellation of Origin No. 2 (30 August)')],
                    [NWA_MK, UKGI_MK]),
        'year': (2005, 'Year of registration as Georgian Appellation of Origin No. 2 by Sakpatenti (30 August 2005).', [NWA_MK, UKGI_MK]),
        'search': ['mukuzani'],
    },
    'ge-kindzmarauli': {
        'history': ('Grown on black-slate alluvial soils in the Kvareli foothills of Kakheti, Saperavi here ripens to high natural sugar, allowing winemakers to halt fermentation and produce Georgia’s best-known naturally semi-sweet red wine. Kindzmarauli was registered by Sakpatenti as Georgian Appellation of Origin No. 787 on 30 March 2006. According to the National Wine Agency specification, 9.3 million bottles of Kindzmarauli were exported in 2014 — 49% of Georgia’s PDO wine exports.',
                    [(2006, 'Registered as Georgian Appellation of Origin No. 787 (30 March)'),
                     (2014, '9.3 million bottles exported (49% of Georgian PDO wine exports)')],
                    [NWA_KZ, UKGI_KZ]),
        'year': (2006, 'Year of registration as Georgian Appellation of Origin No. 787 by Sakpatenti (30 March 2006).', [NWA_KZ, UKGI_KZ]),
        'search': ['kindzmarauli', 'kinzmarauli'],
    },
    'gr-samos': {
        'history': ('Sweet Muscat wines from the stone-terraced mountain slopes of Samos in the eastern Aegean are Greece’s best-known dessert wines abroad. The PDO Samos zone was established in 1970, and Samos is the only Greek Muscat PDO where the island name alone stands for the designation without requiring the word Muscat. Under a special local wine-management system, the Union of Vinicultural Cooperatives of Samos (EOSS) was the sole PDO producer until 2016; since 2016 both cooperative and private wineries have been active.',
                    [(1970, 'PDO Samos production zone established'),
                     (1981, 'EU wine register dates PDO Samos protection from 11 June'),
                     (2016, 'Private wineries permitted to produce PDO Samos alongside EOSS')],
                    [WOG_SAMOS, WOG_SAMOS_ART]),
        'year': (1970, 'PDO Samos was established in 1970 (Wines of Greece). The EU register dates its protection from 11 June 1981.', [WOG_SAMOS]),
        'search': ['samos', 'pdo samos', 'samos muscat'],
    },
    'gr-mantineia': {
        'history': ('Viticulture on the high plateau of Mantineia in Arcadia (central Peloponnese) reaches back to antiquity, attested in the PDO specification by archaeological finds tied to Dionysus and the ancient vine of Pausanias. The modern PDO Mantinia production zone was established in 1971 for crisp dry white and sparkling wines led by the native pink-skinned Moschofilero grape.',
                    [(1971, 'PDO Mantinia production zone established'),
                     (1981, 'EU wine register dates PDO Mantineia protection from 11 June')],
                    [WOG_MANT]),
        'year': (1971, 'PDO Mantinia was established in 1971 (Wines of Greece). The EU register dates its protection from 11 June 1981.', [WOG_MANT]),
        'search': ['mantinia', 'mantineia', 'mantinea', 'pdo mantinia'],
    },
    'hu-somloi': {
        'history': ('Documented viticulture on the solitary volcanic cone of Somló began under King St Stephen, who donated vineyards to Benedictine nuns, followed by Walloon winegrowers settled under King Béla IV and aristocratic estates such as the Esterházys and Zichys. Hill regulations protecting origin and quality were enacted in 1629, 1752 and 1868 before the 1888 phylloxera epidemic and 1946 nationalisation broke the hill into tiny plots. Modern recovery followed the 1987 wine community law, the 2002–2003 PDO rules, the 2012 Somló and Nagy-Somló PDOs, and their 2024 merger under the single Somló PDO.',
                    [(1629, 'First recorded hill regulations protecting origin and quality'),
                     (1888, 'Phylloxera devastates Somló’s vineyards'),
                     (1946, 'Communist nationalisation divides the hill into small plots'),
                     (1987, 'Wine community law revives local quality regulation'),
                     (2002, 'Protected Designation of Origin wine rules adopted (2002–2003)'),
                     (2024, 'Somló and Nagy-Somló PDOs merge into Somló PDO, adding Superior and orange wine')],
                    [BOR_SOMLO]),
        'year': (2002, 'Wines of Hungary records Somló’s PDO wine regulations from 2002–2003 (earlier hill regulations date to 1629, 1752 and 1868; the 2012 Somló and Nagy-Somló PDOs merged in 2024). The EU register dates protection from 17 February 2006.', [BOR_SOMLO]),
        'search': ['somlo', 'somloi', 'nagy-somlo', 'nagy somlo'],
    },
    'hu-szekszard': {
        'history': ('After Roman viticulture around ancient Alisca, Szekszárd and its vineyards first appear in written records in 1061 under King Béla I, with royal charters confirming Szekszárd Abbey in 1267 and 1272. Ottoman rule brought Kadarka (“the Turkish grape”) and red-wine vat fermentation; in the early 18th century German settlers from Hessen and the Pfalz built some 7,000 hillside cellars. A county phylloxera committee formed in 1881 and the Cellar Cooperative in 1929. Local origin-protection rules arrived in 2009, Premium Bikavér in 2012, and the committee-approved Szekszárd Bottle in 2014.',
                    [(1061, 'First written records of Szekszárd and its vineyards'),
                     (1881, 'Tolna County phylloxera committee established'),
                     (1929, 'Szekszárd Cellar Cooperative (Pinceszövetkezet) founded'),
                     (2006, 'EU wine register dates Szekszárd PDO protection from 17 February'),
                     (2012, 'Premium Bikavér category introduced under mandatory PDO specification'),
                     (2014, 'Committee-approved Szekszárd Bottle launched for Kadarka, Kékfrankos and Bikavér')],
                    [BOR_SZEKSZARD]),
        'year': (None, 'No single earlier national founding year is given in the checked sources: vineyards are documented since 1061, the EU register dates PDO protection from 17 February 2006, and Wines of Hungary records Szekszárd’s first modern origin-protection rules in 2009 (updated 2012, 2016 and 2018).', [BOR_SZEKSZARD]),
        'search': ['szekszard', 'szekszardi', 'szekszard bikaver'],
    },
    'si-vipavska-dolina': {
        'history': ('Stretching roughly 40 kilometres between the Trnovo plateau and the Karst in western Slovenia’s Primorska wine region, the Vipava Valley combines Adriatic warmth with cool Alpine air and preserves rare native white varieties — Zelen and Pinela — alongside traditional blends such as Vipavec and Vrtovčan. Slovenia joined the OIV in 1993 and protects Vipavska dolina as a national and EU Protected Designation of Origin (ZOP/PDO), accounting for 35.6% of Primorska’s vineyards (14.5% of Slovenia’s total).',
                    [(1993, 'Slovenia joins the International Organisation of Vine and Wine (OIV)'),
                     (2006, 'EU wine register dates Vipavska dolina PDO protection from 17 February')],
                    [SI_GOV, SI_GOV_Q, EU_VIPAVA]),
        'year': (None, 'No single earlier national founding year is given in the checked sources; Slovenia’s Ministry of Agriculture lists Vipavska dolina among the country’s Protected Designations of Origin (ZOP), and the EU register dates protection from 17 February 2006.', [SI_GOV_Q, EU_VIPAVA]),
        'search': ['vipava', 'vipava valley', 'vipavska dolina'],
    },
    'hr-dingac': {
        'history': ('High on the steep, sun-baked south-western slopes of the Pelješac peninsula, Dingač’s dry-stone terraces of Plavac mali crni were prized for centuries — and frequently imitated. In September 1961 the name Dingač was formally protected, becoming Croatia’s first legally protected wine of controlled origin, followed by international protection and a 1964 scientific monograph cited in the official specification. Upon Croatia’s EU accession, Dingač entered the EU PDO register on 1 July 2013.',
                    [(1961, 'Name Dingač formally protected in September — Croatia’s first protected wine origin'),
                     (1964, 'Reference study “Dingač – čuveno dalmatinsko vino” published'),
                     (2013, 'EU wine register dates Dingač PDO protection from 1 July')],
                    [HR_SPEC, EU_DINGAC, HR_HGK]),
        'year': (1961, 'Protected in September 1961 according to Croatia’s Ministry of Agriculture product specification — Croatia’s first legally protected wine name. The EU register dates PDO protection from 1 July 2013.', [HR_SPEC, HR_HGK]),
        'search': ['dingac', 'dingač', 'peljesac dingac'],
    },
}

# Verified official producer lists for the four Group 7 regions that had none
# Each entry: (list of (name, src, website_or_None), selection_note)
PRODUCERS = {
    'ge-kindzmarauli': (
        [('Kindzmarauli Marani', NWA_DIR, None),
         ('Tbilvino', NWA_DIR, None),
         ('Winery Khareba', NWA_DIR, None),
         ('Badagoni', NWA_DIR, None),
         ('Shumi Winery', NWA_DIR, None)],
        'Five wine companies from Georgia’s undated National Wine Agency register (read in December 2026); the national register confirms each is a registered Georgian wine company, not that each makes this appellation’s wine.',
    ),
    'gr-samos': (
        [('Union of Vinicultural Cooperatives of Samos (EOSS)', WOG_EOSS, None)],
        'The sole Samos winery listed on Wines of Greece’s undated winery directory (read in December 2026); EOSS was the island’s only PDO Samos producer until 2016, since when private wineries have also produced PDO Samos.',
    ),
    'gr-mantineia': (
        [('Domaine Tselepos', WOG_TSELEPOS, None),
         ('Boutari (Mantinia) – Domaine 4Epoches', WOG_BOUTARI_M, None),
         ('Greek Wine Cellars (Mantinia)', WOG_GWC_M, None),
         ('Domaine Spiropoulos', WOG_SPIRO, None),
         ('Semeli', WOG_SEMELI, None)],
        'Five wineries with Mantinia estates or vineyards listed in Wines of Greece’s undated winery directory (read in December 2026); Domaine Spiropoulos and Semeli also operate wineries in Nemea.',
    ),
    'hr-dingac': (
        [('Vina Skaramuča', HR_VD, None),
         ('Madirazza', HR_VD, None),
         ('Grgić vina', HR_VD, None),
         ('Korta Katarina', HR_VD, None),
         ('PZ Putniković', HR_VD, None)],
        'Five Pelješac-based wineries (three in the Dingač cadastral municipalities of Potomje, Pijavičino and Trstenik, plus Orebić and Putniković) from the undated member directory of Udruženje Vino Dalmacije (read in December 2026); that Dalmatia-wide directory does not confirm which members bottle PDO Dingač.',
    ),
}

# Existing official-sourced short lists: clarify source, undated/read status, and any wider-area caveat
SHORT = {
    'ge-tsinandali': 'Five wine companies from Georgia’s undated National Wine Agency register (read in December 2026); the national register confirms each is a registered Georgian wine company, not that each makes this appellation’s wine.',
    'ge-mukuzani': 'Five wine companies from Georgia’s undated National Wine Agency register (read in December 2026); the national register confirms each is a registered Georgian wine company, not that each makes this appellation’s wine.',
    'hu-somloi': 'Five wineries named on Wines of Hungary’s undated Somlói borvidék page (bor.hu, read in December 2026); because the site’s winery directory covers all of Hungary, that source alone does not confirm PDO Somlói bottling for each entry.',
    'hu-szekszard': 'Five wineries named on Wines of Hungary’s undated Szekszárdi borvidék page (bor.hu, read in December 2026); because the site’s winery directory covers all of Hungary, that source alone does not confirm PDO Szekszárd bottling for each entry.',
    'si-vipavska-dolina': 'Five winemakers selected from the undated official Vipava Valley tourist portal directory (Javni zavod za turizem Nova Gorica in Vipavska dolina, read in December 2026). This is a small selection of the valley’s producers.',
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
    if d['completeness'].get('phase') == 'index':
        d['completeness']['phase'] = 'partial'
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'legal boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def wines_and_producers():
    ix = load('data/web/wines.json')
    for rid, (rows, note) in PRODUCERS.items():
        names = [r[0] for r in rows]
        assert len(names) == len(set(names)), rid
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8')) if p.exists() else {'id': rid}
        old = {e['name']: e for e in (w.get('producers') or {}).get('list', [])}
        w['producers'] = {
            'list': [{
                'name': n,
                'website': web or old.get(n, {}).get('website'),
                'photo': old.get(n, {}).get('photo'),
                'source': {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')},
            } for n, src, web in rows],
            'selection_note': note, 'note': None,
        }
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')
        ix[rid] = {**ix.get(rid, {'s': 0}), 'p': len(rows)}

    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')

    (ROOT / 'data/web/wines.json').write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in EAST2.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in EAST2.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(EAST2), 'regions')
