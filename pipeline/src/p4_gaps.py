"""P4 of the polish pass (23 Dec 2026): decanting, keeping and producers from official wine bodies only.

A row about the region itself is a plain sourced row. Advice that a body gives for a wider area (all Bordeaux, all of
Austria) or for a grape in general keeps the "general guide" label and names that area in its first words.
Where no official advice was found the row that was there stays; SEARCHED says where we looked. No prices.
The page's own "checked" date is the day the whole page was read again, so it stays; each new row carries its own date.
Rows changed by hand afterwards are not touched by other scripts; this one can be run again.

Run: python3 pipeline/src/p4_gaps.py [page id ...]   (all pages when none is named)
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
CUR, WIN, WEB = ROOT / 'data/curated', ROOT / 'data/wines', ROOT / 'data/web'
ACC = '2026-12-23'


def S(url, title, publisher, tier='official'):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': tier}


def local(text, *src): return {'text': text, 'src': list(src)}
def wide(text, *src): return {'text': text, 'src': list(src), 'general': True}


CIVB = S('https://www.bordeaux.com/en/wine-tasting-basics/serve/', 'How to serve wine: tips and best practices', 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)')
LOIRE = S('https://www.vinsdeloire.fr/en/wine-encyclopedia/conservation/uncork-refresh-and-decant-loire-wine', 'Uncork, refresh and decant a Loire wine', 'InterLoire (Vins de Loire)')
BIVB = S('https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/using-a-carafe-or-decanter/using-a-carafe-or-decanter-to-express-the-full-aromatic-personality-of-a-wine,3463,17601.html', 'Using a carafe or decanter', 'BIVB, bourgogne-wines.com')
AUSTRIA = S('https://www.oesterreichwein.at/fileadmin/user_upload/PDF/Schulungsunterlage_2020_03_DE_Web_Auszug_Verkostung.pdf', 'Österreich Wein intensiv, training handbook, March 2020, p. 121 (in German)', 'Austrian Wine (Österreich Wein Marketing)')
WA_SERVE = S('https://www.australianwine.com/experience/articles/how-to-serve-wine-like-an-expert', 'How to serve wine like an expert', 'Wine Australia')
RHONE = S('https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-chateauneuf-du-pape', 'Châteauneuf-du-Pape, with the advice on opening and decanting Rhône wines', 'Inter Rhône (Vins Rhône)')
WOSA = S('https://www.wosa.co.za/wosadocs/WINE_WISE_English.pdf', 'Wine Wise, training book, pp. 37 and 60', 'Wines of South Africa')
MARLB = S('https://www.marlboroughwinenz.com/varieties', 'Varieties', 'Wine Marlborough (regional wine body)')
WBC = S('https://winebc.com/taste_terroir/ageability-of-bc-wine/', 'Ageability of BC wine (17 November 2021)', 'Wines of British Columbia')
RRD = S('https://riberaruedawine.com/styles-of-d-o-ribera-del-duero-wines/', 'Styles of D.O. Ribera del Duero wines', 'Ribera y Rueda (joint site of DO Ribera del Duero and DO Rueda)')
ICEX_PRI = S('https://www.foodswinesfromspain.com/en/wine/articles/2021/april/power-and-glory-the-red-wines-of-priorat', 'Power and glory: the red wines of Priorat', 'Foods and Wines from Spain (ICEX)')
WOFA_AGE = S('https://blog.winesofargentina.com/destacadas/why-keep-argentine-vintage-wines/', 'Why keep Argentine vintage wines (1 March 2021)', 'Wines of Argentina')
YT_GOV = S('https://www.yantai.gov.cn/col/col50727/art/2026/art_820d1f0d4b234670a3e2230999627095.html', 'Press conference on the Yantai wine industry, 28 April 2026 (in Chinese)', 'Yantai Municipal Government')

BORDEAUX_DECANT = 'General guide for Bordeaux wine: a young wine can go into a decanter from a few minutes to several hours ahead. From about ten years old, smell it first and use a carafe only if air helps; a fragile old wine is best left in its bottle.'
RHONE_DECANT = 'General guide for Rhône wine: pour young wines, reds above all, into a wide decanter, or open them a few hours ahead. Pour an old wine gently into a narrow one, because too much air can weaken it.'

ROWS = {
    # ---- hero pages
    'ar-mendoza': {'age': local('Good Malbec keeps for ten years. Malbec from 26 Mendoza vineyards, bottled in 2010, still showed its own aromas a decade later in a trial by the Catena Institute, a wine family’s research body.', WOFA_AGE)},
    'at-wachau': {'decant': wide('General guide for Austrian white wine: air helps powerful whites that are still young and closed or that aged in barrel, from about 12.5% alcohol. It can also cost scent, so use a narrow decanter for older wines. No time is given.', AUSTRIA)},
    'au-barossa-valley': {'decant': wide('General guide for Australian wine: about 30 to 60 minutes in a decanter for young, heavier reds such as Shiraz. Delicate older wines need less; taste first.', WA_SERVE)},
    'ca-okanagan-valley': {'age': wide('General guide for British Columbia wine: the best bottles can keep for up to 10 years, and a few have been opened at 20. No figure is given for the Okanagan alone.', WBC)},
    'es-priorat': {'age': local('Powerful red blends of Garnacha and Cariñena that are made to age. The official source gives no number of years.', ICEX_PRI)},
    'es-ribera-del-duero': {'age': local('Reserva and Gran Reserva can go on developing in the bottle for decades after they are released. Joven wines are aged little or not at all before sale. No number of years is given for Joven or Crianza.', RRD)},
    'fr-bourgogne': {'decant': local('Optional. A very young or closed wine can spend a couple of hours in a wide carafe, and powerful whites aged in oak gain from it too. Decant an old wine just before you taste it.', BIVB)},
    'fr-chateauneuf-du-pape': {'decant': wide(RHONE_DECANT, RHONE)},
    'fr-pauillac': {'decant': wide(BORDEAUX_DECANT, CIVB)},
    'fr-sancerre': {'decant': wide('General guide for Loire wine: decant one to two hours before serving; powerful whites gain from it too. Pour old wines gently off their deposit.', LOIRE)},
    'nz-marlborough': {'age': local('Pinot Noir: 2–5 years. Vintage sparkling wine: 2–5 years or more; most other sparkling wine is ready when you buy it. No number of years is given for Sauvignon Blanc.', MARLB)},
    'za-stellenbosch': {'age': wide('General guide for South African Cabernet Sauvignon: the best need at least five years in bottle. No figure is given for Stellenbosch or for its blends.', WOSA),
                        'decant': wide('General guide for South African wine: an aged wine can be decanted to leave its deposit behind. No time is given.', WOSA)},
}

# looked for on 2026-12-23, no official advice found; the general row that was there stays
SEARCHED = {
    'decant': {
        'ar-mendoza': 'Wines of Argentina (site and blog), INV, Mendoza government', 'de-rheingau': 'DWI (handbook, site), VDP, rheingau.com',
        'es-priorat': 'DOQ Priorat, ICEX, Turisme Priorat', 'es-ribera-del-duero': 'riberadelduero.es, riberaruedawine.com, ICEX',
        'hu-tokaj': 'Wines of Hungary, Tokaj sites', 'it-barbaresco': 'Consorzio, Enoteca Regionale, Strada del Barolo, Ente Turismo',
        'nz-marlborough': 'nzwine.com, marlboroughwinenz.com', 'cl-valle-del-maipo': 'Wines of Chile, Marca Chile, Chile Travel',
        'cn-yantai-pu-tao-jiu': 'Yantai government, Yantai wine bureau', 'ca-okanagan-valley': 'winebc.com', 'us-willamette-valley': 'oregonwine.org, willamettewines.com'},
    'age': {'cl-valle-del-maipo': 'Wines of Chile, Marca Chile, Chile Travel', 'cn-yantai-pu-tao-jiu': 'Yantai government, Yantai wine bureau'},
}

APR = lambda slug, name: S(f'https://valedosvinhedos.com.br/experiencia/{slug}', f'{name}, winery page (in Portuguese)', 'APROVALE, the winegrowers’ association of the Vale dos Vinhedos')
PRODUCERS = {
    'br-vale-dos-vinhedos': {
        'list': [(n, APR(s, n), w) for n, s, w in (('Casa Valduga', 'casa-valduga-complexo-enoturistico', 'http://www.casavalduga.com.br'), ('Lidio Carraro', 'lidio-carraro-vinicola-boutique', 'https://www.lidiocarraro.com/br'),
            ('Pizzato', 'pizzato', 'http://www.pizzato.net/'), ('Vinhos Don Laurindo', 'vinhos-don-laurindo', 'https://www.donlaurindo.com.br/'), ('Vinícola Miolo', 'vinicola-miolo', 'https://www.miolo.com.br/'))],
        'selection': 'A selection of well-known wineries, in no order of quality; each one has its own page on the site of APROVALE, the association that manages the designation. Being listed does not mean that every wine a winery makes carries the D.O. name.',
        'tiers': 'Five wineries are listed under Producers to know; no official producer ranking exists.'},
    'cn-yantai-pu-tao-jiu': {
        'list': [(n, YT_GOV, None) for n in ('Changyu (张裕)', 'Junding (君顶)', 'Domaine de Long Dai (瓏岱)', 'Longting (龙亭)', 'Taoniuling (逃牛岭)')],
        'selection': 'A selection of wineries that the Yantai city government named at its press conference on the wine industry, in no order of quality. Being named there does not mean that every wine a winery makes carries the protected name.',
        'tiers': 'Five wineries are listed under Producers to know; no official producer ranking exists.'},
}


def save(p, d, web=False):
    p.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')) if web else json.dumps(d, ensure_ascii=False, indent=1), encoding='utf8')


def main():
    n = 0; only = set(sys.argv[1:])
    for i, rows in ROWS.items():
        if only and i not in only: continue
        p = CUR / f'{i}.json'; d = json.loads(p.read_text('utf8'))
        for k, v in rows.items(): d[k] = v; n += 1
        save(p, d)
    ip = WEB / 'wines.json'; ix = json.loads(ip.read_text('utf8'))
    for i, x in PRODUCERS.items():
        if only and i not in only: continue
        p = WIN / f'{i}.json'; w = json.loads(p.read_text('utf8')) if p.exists() else {'id': i}
        w['producers'] = {'list': [{'name': nm, 'website': web, 'photo': None, 'source': {k: s[k] for k in ('url', 'title', 'publisher', 'accessed')}} for nm, s, web in x['list']],
                          'selection_note': x['selection'], 'note': x.get('note')}
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
        ix[i] = {'s': len((w.get('styles') or {}).get('list') or []), 'p': len(x['list'])}
        c = CUR / f'{i}.json'
        if c.exists():
            d = json.loads(c.read_text('utf8')); d['producers'] = {'tiers': (d.get('producers') or {}).get('tiers') or [], 'note': x['tiers']}; save(c, d)
    save(ip, ix, True)
    print(n, 'rows written')


if __name__ == '__main__': main()
