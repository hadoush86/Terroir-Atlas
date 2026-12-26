"""Tier 5, third list, group 14 (26 Dec 2026): nine wine regions across Europe (final group of the 63).

Leithaberg, Mittelburgenland, Carnuntum (Austria); Vaud, Neuchâtel (Switzerland);
English (United Kingdom); Codru (Moldova); Malta (Malta); Côtes de Sambre et Meuse (Belgium).

Run after t5_south3.py, before build_curated.py. Safe to run again: every value is set, not appended.
All Austrian Wine, Swiss Wine, GOV.UK, ONVV (Wine of Moldova), Service public de Wallonie and
eAmbrosia pages cited here were read on 26 December 2026. Existing EU/UK official_texts stay intact.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}
OWN = 'Summary, in our own words, of '

AT_LEI = S('https://www.austrianwine.com/our-wine/winegrowing-regions/burgenland/leithaberg-incl-rust', 'Leithaberg (incl. Rust)', 'Austrian Wine Marketing Board')
AT_MB = S('https://www.austrianwine.com/our-wine/winegrowing-regions/burgenland/mittelburgenland', 'Mittelburgenland', 'Austrian Wine Marketing Board')
AT_DAC = S('https://www.austrianwine.com/our-wine/strategy-for-origin-marketing/qualitaetswein-with-regional-typicity-dac', 'Qualitätswein with regional typicity (DAC)', 'Austrian Wine Marketing Board')
AT_HIS = S('https://www.austrianwine.com/our-wine-/history', 'History of Austrian wine', 'Austrian Wine Marketing Board')

CH_VD = S('https://www.swisswine.com/en/swiss-wine-regions/vaud-wine-region', 'Wine region of the canton of Vaud', 'Swiss Wine Promotion')
CH_3L = S('https://www.swisswine.com/en/swiss-wine-regions/three-lakes-wine-region', 'Three Lakes wine region (Neuchâtel)', 'Swiss Wine Promotion')

GB_PDO = S('https://assets.publishing.service.gov.uk/media/5fd361f48fa8f54d6545da82/pfn-english-wine-pdo.pdf', 'English Wine — Protected Designation of Origin (PDO) specification', 'DEFRA (GOV.UK)')
GB_QWS = S('https://www.gov.uk/government/publications/uk-quality-wine-schemes-guidance-still-wines/uk-quality-wine-schemes-guidance-still-wines', 'UK Quality Wine Schemes guidance — still wines', 'DEFRA (GOV.UK)')

MD_ONVV = S('https://wineofmoldova.com/', 'Wine of Moldova — Protected Geographical Indications', 'Oficiul Național al Viei și Vinului (ONVV)')
MD_COD = S('https://wineofmoldova.com/ro/codru-regiune-igp/', 'IGP Codru (in Romanian)', 'Oficiul Național al Viei și Vinului (ONVV)')
MD_AG = S('https://www.db.agepi.md/GeogrIndications/Details.aspx?id=3211', 'AGEPI national register: CODRU (IG-1)', 'AGEPI, State Agency on Intellectual Property of the Republic of Moldova')

MT_EU = S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', 'eAmbrosia single document PDO-MT-A1630 (Malta)', 'European Commission, eAmbrosia')
BE_EU = S('https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/10202', 'Cahier des charges AOP Côtes de Sambre et Meuse (in French)', 'European Commission, eAmbrosia')
BE_WAL = S('https://agriculture.wallonie.be/files/20182/21867/l%C3%A9gislation%20vitivinicole.pdf', 'La législation vitivinicole en Wallonie (in French)', 'Service public de Wallonie')

EUROPE3 = {
    'at-leithaberg': {
        'year': (2010, 'Leithaberg DAC launched 1 September 2010 (from 2009 white / 2008 red vintages)', [AT_HIS]),
        'history': (
            'One of Central Europe’s oldest wine areas—Celtic Hallstatt burial mounds at Zagersdorf (8th century BC) yielded grape seeds. On the Burgenland slopes of the Leitha Range west of Lake Neusiedl, Leithaberg DAC was introduced in 2010 for mineral, slate-and-limestone dry whites and Blaufränkisch reds.',
            [(2010, 'Leithaberg DAC is introduced on the market')],
            [AT_LEI, AT_HIS],
        ),
        'search': ['leithaberg', 'leithaberg dac'],
    },
    'at-mittelburgenland': {
        'year': (2006, 'Mittelburgenland DAC established from the 2005 vintage', [AT_MB]),
        'history': (
            'Known as “Blaufränkischland” for its concentration of Austria’s flagship red grape around Deutschkreutz, Horitschon, Lutzmannsburg and Neckenmarkt, Mittelburgenland became a DAC from the 2005 vintage for fruity, spicy Blaufränkisch.',
            [(2005, 'First Mittelburgenland DAC vintage')],
            [AT_MB],
        ),
        'search': ['mittelburgenland', 'mittelburgenland dac', 'blaufrankischland'],
    },
    'at-carnuntum': {
        'year': (2019, 'Carnuntum DAC established in 2019', [AT_HIS]),
        'history': (
            'Stretching east of Vienna to the Slovak border along the Danube, Carnuntum became in 2019 the first DAC region in Lower Austria (Niederösterreich) to include red wines—Blaufränkisch and Zweigelt—alongside Grüner Veltliner, Chardonnay and Pinot Blanc.',
            [(2019, 'Carnuntum DAC is established')],
            [AT_HIS, AT_DAC],
        ),
        'search': ['carnuntum', 'carnuntum dac'],
    },
    'ch-vaud': {
        'history': (
            'Accounting for 26% of Switzerland’s vineyard area along Lake Geneva and the foothills of the Alps, Canton Vaud is the historic heartland of Chasselas, encompassing terraced Lavaux, Chablais, La Côte, Bonvillars and Côtes de l’Orbe.',
            [],
            [CH_VD],
        ),
        'land': (
            OWN + 'the Swiss Wine Promotion Vaud regional guide.\n\n'
            'Spanning Lake Geneva’s terraced slopes (Lavaux, La Côte), the Alpine foothills of Chablais (about 590 ha) and northern districts (Bonvillars, Côtes de l’Orbe, Vully), Vaud holds 7 AOCs and 3 AOC Grand Crus (Calamin, Dézaley, Dézaley-Marsens). Chasselas covers 59% of the vineyard (2,233 ha), ahead of Pinot Noir (13%, 476 ha) and Gamay (8%, 311 ha).',
            [CH_VD],
        ),
        'search': ['vaud', 'vaud switzerland', 'canton de vaud'],
    },
    'ch-neuchatel': {
        'history': (
            'Extending over roughly 600 ha along the northern shore of Lake Neuchâtel in Switzerland’s Three Lakes region, Neuchâtel is one of the country’s most traditional wine-growing areas, renowned for crisp Chasselas and fine Pinot Noir.',
            [],
            [CH_3L],
        ),
        'land': (
            OWN + 'the Swiss Wine Promotion Three Lakes regional guide.\n\n'
            'About 600 ha of vineyards along the northern shore of Lake Neuchâtel, where a mild lakeside climate and sandstone-rich soils bring freshness and elegance to Chasselas, Chardonnay and structured Pinot Noir.',
            [CH_3L],
        ),
        'search': ['neuchatel', 'neuchâtel', 'neuchatel switzerland'],
    },
    'gb-english': {
        'history': (
            'Protected as a Protected Designation of Origin (PDO) under UK Geographical Indication law, English wine is grown close to the northern viticultural limit above 49.9° N, becoming internationally recognised for crisp, high-acid traditional-method sparkling wines and aromatic still wines.',
            [],
            [GB_PDO, GB_QWS],
        ),
        'search': ['english wine', 'english pdo', 'england wine'],
    },
    'md-codru': {
        'history': (
            'One of Moldova’s four Protected Geographical Indications (protected nationally and in the EU), IGP Codru was registered with AGEPI on 14 July 2013. The central Moldovan region is also home to the historic underground wine cellars of Cricova and Mileștii Mici.',
            [(2013, 'IGP Codru is registered in Moldova (AGEPI IG-1)')],
            [MD_AG, MD_ONVV, MD_COD],
        ),
        'land': (
            OWN + 'the AGEPI national register and Wine of Moldova (ONVV) guides.\n\n'
            'Central Moldova’s flagship PGI wine region, producing white, rosé, red, sparkling and liqueur wines from both native varieties (Fetească Albă, Fetească Regală, Fetească Neagră) and international grapes such as Cabernet Sauvignon and Riesling.',
            [MD_AG, MD_ONVV, MD_COD],
        ),
        'search': ['codru', 'codru moldova', 'igp codru'],
    },
    'mt-malta': {
        'history': (
            'Malta’s main Protected Designation of Origin (DOK Malta, EU PDO-MT-A1630) covers dry, medium-dry and sweet white, rosé and red wines made on the island from indigenous Girgentina and Ġellewża alongside Mediterranean and international varieties.',
            [],
            [MT_EU],
        ),
        'search': ['malta', 'dok malta', 'malta wine'],
    },
    'be-cotes-de-sambre-et-meuse': {
        'year': (2004, 'Recognised at national level by the Walloon Government Decree of 27 May 2004', [BE_EU, BE_WAL]),
        'history': (
            'Belgium’s Walloon still-wine Protected Designation of Origin, Côtes de Sambre et Meuse was recognised on 27 May 2004 by decree of the Walloon Government for dry white, rosé and red wines from the Meuse river basin.',
            [(2004, 'Côtes de Sambre et Meuse is recognised as an AOP in Wallonia')],
            [BE_EU, BE_WAL],
        ),
        'search': ['cotes de sambre et meuse', 'côtes de sambre et meuse', 'sambre et meuse'],
    },
}

SHORT = {
    'at-leithaberg': 'An unranked selection of wineries from the Austrian Wine directory (2019), read in December 2026; the list covers a wider area. Each name shows its own source.',
    'at-carnuntum': 'An unranked selection of wineries from the Austrian Wine directory (2019), read in December 2026; the list covers a wider area. Each name shows its own source.',
    'gb-english': 'An unranked selection of English wineries from the official directory shown under each name, read in December 2026; the directory carries no publication date.',
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if 'year' in x:
        yr, note, ysrc = x['year']
        d.setdefault('classification', {})['year_created'] = {'value': yr, 'unit': 'year', 'sources': ysrc, 'note': note}
    if 'land' in x:
        d.setdefault('official_texts', {})['link'] = {'text': x['land'][0], 'lang': 'en', 'machine_translated': False, 'sources': x['land'][1]}
    if isinstance(d.get('completeness'), dict) and 'missing' in d['completeness']:
        d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m not in ('all content groups', 'soil, history, highlights, food')]
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def producers():
    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in EUROPE3.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in EUROPE3.items():
        apply(rid, x)
    producers()
    search_names()
    print(len(EUROPE3), 'regions')
