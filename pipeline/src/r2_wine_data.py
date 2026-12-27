"""R2 (ta-v10-214) wine & data quality step:
  1. Adds official-source-backed history to the 8 flagship curated regions missing it in data/regions/*.json.
  2. Disambiguates identical-subtitle duplicate region names in data/web/search.json (Argentina provinces).
  3. Upgrades verified HTTPS-capable http:// URLs across data/regions, data/wines, and data/web (incl. list_dates.json).

Idempotent: safe to run repeatedly in tests/rebuild_gate.py (SAFE).
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
ACC = '2026-12-27'


def S(url, title, publisher, tier='official'):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': tier}


FLAGSHIP_HISTORY = {
    'de-mosel': {
        'text': 'Considered Germany’s oldest wine-growing region, viticulture along the Mosel, Saar and Ruwer rivers dates back to Roman settlement, with archaeological wine-press remains such as Piesport and historic cellars in Trier. Steep slate slopes carved between the Hunsrück and Eifel hills shaped the region’s long specialization in Riesling across 524 single vineyard sites (Einzellagen).',
        'sources': [
            S('https://www.winesofgermany.com/our-regions', 'Our regions — Mosel', 'Deutsches Weininstitut (Wines of Germany)'),
            S('https://www.ch.deutscheweine.de/regionen/anbaugebiet/72/mosel', 'Mosel (in German)', 'Deutsches Weininstitut'),
        ],
    },
    'es-rioja': {
        'text': 'Viticulture along the Ebro valley dates back to Roman antiquity. Growers adopted a common bottle seal in 1560 and founded the Real Junta de Cosecheros in 1787 to protect quality and trade. Rioja became Spain’s oldest Designation of Origin (DO) in 1925 (with its Consejo Regulador established in 1926) and Spain’s first Qualified Designation of Origin (DOCa) in 1991; in 2017 the appellation added Viñedo Singular, Zone and Municipal origin tiers alongside quality sparkling wines.',
        'key_dates': [
            {'year': 1560, 'event': 'Common Rioja producer seal adopted'},
            {'year': 1787, 'event': 'Real Junta de Cosecheros founded'},
            {'year': 1925, 'event': 'Recognised as Spain’s first Designation of Origin (DO)'},
            {'year': 1991, 'event': 'Awarded Spain’s first Qualified Designation of Origin (DOCa)'},
            {'year': 2017, 'event': 'Viñedo Singular, Zone/Municipal and sparkling categories introduced'},
        ],
        'sources': [
            S('https://riojawine.com/en-us/the-designation/history/', 'History of DOCa Rioja', 'Consejo Regulador DOCa Rioja'),
        ],
    },
    'fr-bordeaux': {
        'text': 'Vinegrowing along the Garonne and Dordogne rivers dates back over 2,000 years, expanding through medieval maritime trade with England and northern Europe. Leading Médoc estates and Sauternes were formally ranked in the 1855 Classification, and the regional AOC Bordeaux was recognised by French decree on 14 November 1936 as part of France’s founding appellation framework.',
        'key_dates': [
            {'year': 1855, 'event': '1855 Classification of Médoc (and Haut-Brion) and Sauternes/Barsac'},
            {'year': 1936, 'event': 'AOC Bordeaux recognised by decree (14 November 1936)'},
        ],
        'sources': [
            S('https://www.bordeaux.com/en/designations/bordeaux-bordeaux-superieur-and-cremant/', 'Bordeaux, Bordeaux Supérieur and Crémant', 'Conseil Interprofessionnel du Vin de Bordeaux (CIVB)'),
        ],
    },
    'fr-hermitage': {
        'text': 'Viticulture on the granite hill above Tain-l’Hermitage dates back to Roman antiquity (the “wines of Vienne”). The name honours 13th-century knight Gaspard de Stérimberg, who built a hermitage on the hill in 1224 and replanted vines. AOC Hermitage (spelled with or without an H) was officially recognised by decree on 4 March 1937 across the Drôme communes of Tain-l’Hermitage, Crozes-Hermitage and Larnage.',
        'key_dates': [
            {'year': 1224, 'event': 'Hermitage chapel founded on the hill by Gaspard de Stérimberg'},
            {'year': 1937, 'event': 'AOC Hermitage recognised by decree (4 March 1937)'},
        ],
        'sources': [
            S('https://www.inao.gouv.fr/en/decision-protection-naming-hermitage', 'Decision to protect the Hermitage name', 'Institut national de l’origine et de la qualité (INAO)'),
            S('https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-hermitage', 'Côtes du Rhône Cru AOC Hermitage', 'Inter Rhône'),
        ],
    },
    'it-chianti': {
        'text': 'Chianti wine production expanded across central Tuscany from the 17th and 18th centuries, with Baron Bettino Ricasoli’s 1872 formula establishing Sangiovese as the core grape. Chianti was recognised as a DOC in 1967 and elevated to DOCG in 1984; in 1996 Chianti Classico became a separate, independent DOCG with its own regulations and territory.',
        'key_dates': [
            {'year': 1967, 'event': 'Recognised as DOC Chianti'},
            {'year': 1984, 'event': 'Elevated to DOCG Chianti'},
            {'year': 1996, 'event': 'Chianti Classico separated into an independent DOCG'},
        ],
        'sources': [
            S('https://www.chianticlassico.com/en/consortium/history-of-chianti-classico/', 'History of Chianti Classico (and separation from Chianti)', 'Consorzio Vino Chianti Classico'),
        ],
    },
    'it-chianti-classico': {
        'text': 'The historic Chianti territory between Florence and Siena was first legally delimited in 1716 by the edict (Bando) of Grand Duke Cosimo III de’ Medici. Baron Bettino Ricasoli codified a Sangiovese-led blend in 1872, and growers founded Italy’s first wine consortium in Radda in Chianti on 14 May 1924 with the Black Rooster (Gallo Nero) emblem. A 1932 ministerial decree added the “Classico” suffix; Chianti Classico became an independent DOCG in 1996, prohibited white grapes from the 2006 vintage (minimum 80% Sangiovese), and introduced the Gran Selezione tier in 2013.',
        'key_dates': [
            {'year': 1716, 'event': 'Bando di Cosimo III de’ Medici delimits the historic zone'},
            {'year': 1924, 'event': 'Consortium founded in Radda in Chianti with the Black Rooster'},
            {'year': 1932, 'event': '“Chianti Classico” suffix officially introduced'},
            {'year': 1996, 'event': 'Chianti Classico becomes an independent DOCG'},
            {'year': 2006, 'event': 'First vintage made exclusively from red grapes (≥80% Sangiovese)'},
        ],
        'sources': [
            S('https://www.chianticlassico.com/en/consortium/history-of-chianti-classico/', 'History of Chianti Classico', 'Consorzio Vino Chianti Classico'),
            S('https://www.chianticlassico.com/en/100-years/timeline/', 'Chianti Classico Timeline', 'Consorzio Vino Chianti Classico'),
        ],
    },
    'it-marino': {
        'text': 'Viticulture on the volcanic slopes of the Alban Hills south of Rome has ancient Roman roots and long supplied the city of Rome. Marino was officially recognised as a Denominazione di Origine Controllata (DOC) by Presidential Decree (DPR) on 6 August 1970 (published in the Gazzetta Ufficiale No. 279 on 3 November 1970).',
        'key_dates': [
            {'year': 1970, 'event': 'Recognised as DOC Marino (DPR 6 August 1970; G.U. 279, 3 November 1970)'},
        ],
        'sources': [
            S('https://www.arsial.it/wp-content/uploads/2026/04/Volume-Vini-2026.pdf', 'Lazio Vini DOP e IGP 2026 (in Italian)', 'ARSIAL, Region of Lazio'),
        ],
    },
    'it-prosecco': {
        'text': 'Glera viticulture across the foothills and plains between the Dolomites and the Adriatic Sea has centuries of local tradition in northeastern Italy. To protect the geographical name, Prosecco was formally established as a Denominazione di Origine Controllata (DOC) by Italian Ministerial Decree on 17 July 2009 (EU registered 1 August 2009) across nine provinces of Veneto and Friuli Venezia Giulia, alongside the separate hillside DOCGs of Conegliano Valdobbiadene and Asolo.',
        'key_dates': [
            {'year': 2009, 'event': 'Prosecco DOC established by Ministerial Decree (17 July 2009; EU registered 1 August 2009)'},
        ],
        'sources': [
            S('https://www.prosecco.wine/en/prosecco/production-regulation/', 'Production regulation', 'Consorzio Tutela Prosecco DOC'),
        ],
    },
}

# Disambiguate identical-subtitle duplicate region names in data/web/search.json
SEARCH_SUBTITLE_OVERRIDES = {
    'ar-san-carlos-mendoza': 'I.G. · Mendoza, Argentina',
    'ar-san-carlos-salta': 'I.G. · Salta, Argentina',
    'ar-rivadavia-mendoza': 'I.G. · Mendoza, Argentina',
    'ar-rivadavia-san-juan': 'I.G. · San Juan, Argentina',
    'ar-san-martin-mendoza': 'I.G. · Mendoza, Argentina',
    'ar-san-martin-san-juan': 'I.G. · San Juan, Argentina',
    'ar-sarmiento-chubut': 'I.G. · Chubut, Argentina',
    'ar-sarmiento-san-juan': 'I.G. · San Juan, Argentina',
}

# Verified HTTP-only / unreachable-over-HTTPS hosts (checked 2026-12-27) + XML namespace host
KEEP_HTTP_HOSTS = {
    'www.w3.org',
    'catalogoviti.politicheagricole.it',
    'dspace.aua.gr',
    'winesofroussillon.com',
    'www.andreperret.com',
    'www.arpepe.com',
    'www.chateau-climens.fr',
    'www.chateaudangles.com',
    'www.costador.net',
    'www.domaine-capmartin.com',
    'www.domaine-faury.fr',
    'www.domainebousquet.com',
    'www.domainejlchave.fr',
    'www.domainelaulan.com',
    'www.domainelesbruyeres.fr',
    'www.fincalomasblancas.com',
    'www.galoupet.com',
    'www.hirtzberger.com',
    'www.lebensministerium.at',
    'www.mccaycellars.com',
    'www.ninofranco.it',
    'www.pech-redon.com',
    'www.scacciadiavoli.it',
    'www.stonier.com.au',
    'www.terrevieille.com',
    'www.vallechiesa.it',
    'www.vinhosbatalha.com.br',
    'www.wdce.com.au',
}

HTTP_URL_RE = re.compile(r'http://([A-Za-z0-9.-]+)(/[^\s"\'<>\\]*)?')


def upgrade_http_str(s):
    def repl(m):
        host = m.group(1)
        if host.lower() in KEEP_HTTP_HOSTS:
            return m.group(0)
        return 'https://' + host + (m.group(2) or '')
    return HTTP_URL_RE.sub(repl, s)


def main():
    # 1. Flagship history additions in data/regions/*.json (canonical indent=1)
    hist_added = 0
    for rid, h in FLAGSHIP_HISTORY.items():
        p = ROOT / f'data/regions/{rid}.json'
        obj = json.loads(p.read_text('utf8'))
        if obj.get('history') != h:
            obj['history'] = h
            hist_added += 1
        p.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + '\n', 'utf8')

    # 2. Disambiguate identical-subtitle duplicate region names in data/web/search.json
    sp = ROOT / 'data/web/search.json'
    sitems = json.loads(sp.read_text('utf8'))
    sub_fixed = 0
    for it in sitems:
        if it.get('k') == 'region' and it.get('id') in SEARCH_SUBTITLE_OVERRIDES:
            want = SEARCH_SUBTITLE_OVERRIDES[it['id']]
            if it.get('s') != want:
                it['s'] = want
                sub_fixed += 1
    if sub_fixed:
        sp.write_text(json.dumps(sitems, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 3. Upgrade verified http:// -> https:// across data/regions, data/wines, data/web
    upgraded_files = 0
    for rel_dir in ('data/regions', 'data/wines', 'data/web'):
        d = ROOT / rel_dir
        for p in sorted(d.glob('*.json')):
            if p.name == 'tile_sites.json':
                continue
            txt = p.read_text('utf8')
            if 'http://' not in txt:
                continue
            new_txt = upgrade_http_str(txt)
            if new_txt != txt:
                p.write_text(new_txt, 'utf8')
                upgraded_files += 1

    print(f'r2_wine_data: {hist_added} flagship histories added, {sub_fixed} search subtitles disambiguated, {upgraded_files} data files upgraded to https')


if __name__ == '__main__':
    main()
