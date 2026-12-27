"""Facts gate: what the page lock and the rebuild gate cannot see, because source and page agree and are both wrong.

1. False figure: every "general guide by grape" row is read back sentence by sentence and held against a second, hand-checked
   copy of the figures (tests/facts_reviewed.json). It also has to cite the pages of exactly the grapes it names, and to
   name every main grape of the page, either with its figure or as one for which no figure was found.
   NOT caught: a figure read wrongly from the guide and typed the same way in both places, and a wrong number in a region's
   own sentence ("15 to 30 years"); above 30 years such a number must be on a reviewed list, below that only a reader sees it.
2. Shop as source: "Keeps for", "Decanting" and producers accept only sites on the reviewed list, whatever the source calls
   itself. Elsewhere a site, or a new label for a known site, has to be reviewed first, and the rows that still rest on a
   shop, producer or wine guide are a fixed list that may only get shorter.
3. Missing date: every source needs a link, title, publisher and a real reading date, and on region pages its kind.
   A producer list from 2024 or earlier, or from a magazine, has to state its year on the page.
   data/web/list_dates.json holds the year of each list for the caption on the page: a source that shows a year must be in it,
   with that year, and nothing else may be.
4. Repeated producer: no name twice in one list (also spelled a little differently), no website twice, no new plain-http link.

Run: python3 tests/facts_gate.py                    check
     python3 tests/facts_gate_test.py            prove on broken copies that each check fails when it should
     python3 tests/facts_gate.py --site example.org say that a new site was looked at and is fit for where it is used now
"""
import datetime, json, pathlib, re, sys, unicodedata
from urllib.parse import urlsplit

args = sys.argv[1:]
ROOT = pathlib.Path(args[args.index('--root') + 1]) if '--root' in args else pathlib.Path(__file__).resolve().parents[1]
REVIEWED = ROOT / 'tests/facts_reviewed.json'
R = json.loads(REVIEWED.read_text('utf8'))
KEY = ('age', 'decant', 'producers')
KINDS = {'official', 'reliable', 'secondary', 'scholarly'}
GUIDE = 'General guide by grape, not a rule of the region. '
DATED = 2024  # a list from this year or before states its year; raise it after going through the newer lists
MAGAZINES = ('decanter.com', 'jamessuckling.com', 'thegrapevinemagazine.net')
GENERIC = set('''bodega bodegas bodegues celler winery wines wine estate estates domaine domaines chateau maison weingut cantina cantine tenuta azienda
agricola vineyard vineyards the di de la le les del du des y e and et cave caves vinicola quinta family societa cellars vigneti fattoria castello poderi podere'''.split())
bad = []


def load(g): return {f.stem: json.loads(f.read_text('utf8')) for f in sorted((ROOT / 'data' / g).glob('*.json'))}


def sources(o, at=''):
    if isinstance(o, dict):
        if 'url' in o: yield at, o
        for k, v in o.items(): yield from sources(v, f'{at}.{k}' if at else k)
    elif isinstance(o, list):
        for v in o: yield from sources(v, at)


def site(url): return (urlsplit(url or '').hostname or '').removeprefix('www.')


def names(t): return [x for x in re.split(r', | and | or ', t.strip()) if x]


def guide(i, k, page):
    """The row must say what the second copy of the figures says, about every main grape."""
    row = page[k]; t = row['text'][len(GUIDE):]; at = f'{i} {k}'; said = {}; none = []
    note = R['notes'].get(f'{i}.{k}', '')
    if note:
        if not t.endswith(note): bad.append(f'{at}: the reviewed note is gone: {note!r}')
        t = t.removesuffix(note)
    m = re.search(r' No figure was found for (.+?)\.$', t)
    if m: none = names(m[1]); t = t[:m.start()]
    if k == 'age':
        m = re.fullmatch(r'Good bottles can keep: (.+)\.', t); rest = '' if m else t
        for part in m[1].split('; ') if m else []:
            p = re.fullmatch(r'(.+?) (\d+(?:–\d+)?(?: or more)? years)', part)
            if p: said.update(dict.fromkeys(names(p[1]), p[2]))
            else: rest = part
    else:
        rest = t.removeprefix('For red wines: ')
        m = re.search(r'(?:^|\. )([^.;]+): no decanting needed\.$', rest)
        if m: said.update(dict.fromkeys(names(m[1]), '0')); rest = rest[:m.start()] + ('.' if m.start() else '')
        rest = rest.removesuffix(' in a decanter.')
        for part in filter(None, rest.split('; ')):
            p = re.fullmatch(r'(.+) about (30 minutes|an hour)', part)
            if p: said.update(dict.fromkeys(names(p[1]), {'30 minutes': '30', 'an hour': '60'}[p[2]])); rest = ''
            else: rest = part; break
    if rest or not said: bad.append(f'{at}: this part of the row cannot be checked: {rest or t!r}')
    cited = {site(s['url']) + urlsplit(s['url']).path.rstrip('/') for s in row.get('src', [])}; want = set()
    for n, v in said.items():
        f = R['figures'].get(n)
        if not f: bad.append(f'{at}: no reviewed figure for {n!r}'); continue
        want.add('winefolly.com/' + f['page'])
        if v != f[k]: bad.append(f'{at}: says {n} {v}, the reviewed figure is {f[k]}')
    if cited != want: bad.append(f'{at}: cites {sorted(cited - want)} without using it, or misses {sorted(want - cited)}')
    for n in none:
        if n not in R['no_figure'] and not note: bad.append(f'{at}: says no figure for {n!r}, which was not looked up')
    g = page['grape']; g = g if isinstance(g, str) else g['text']
    if not g.startswith('Many grapes'):
        have = {n.split(' (')[0].casefold() for n in (*said, *none)}
        for n in names(g):
            if n.split(' (')[0].casefold() not in have: bad.append(f'{at}: leaves out the main grape {n}')


def plain(n):
    n = unicodedata.normalize('NFKD', re.sub(r'\(.*?\)', '', n).replace('ø', 'o').replace('ß', 'ss')).encode('ascii', 'ignore').decode().lower()
    w = re.findall('[a-z0-9]+', n)
    return ' '.join(sorted(x for x in w if x not in GENERIC) or w)


def main():
    curated, wines = load('curated'), load('wines')
    known, used, weak, only = R['sites'], {}, set(), {}
    today = datetime.date.today() + datetime.timedelta(days=1)
    n = {'guide': 0, 'sources': 0, 'lists': 0}
    dates, dated = json.loads((ROOT / 'data/web/list_dates.json').read_text('utf8')), set()

    def source(where, place, s, kinds):
        n['sources'] += 1
        for k in ('url', 'title', 'publisher'):
            if not str(s.get(k) or '').strip(): bad.append(f'{where}: a source has no {k}')
        try: d = datetime.date.fromisoformat(s.get('accessed') or '')
        except ValueError: bad.append(f'{where}: no reading date on {s.get("url")}')
        else:
            if not datetime.date(2026, 12, 1) <= d <= today: bad.append(f'{where}: reading date {d} cannot be right')
        kind = s.get('tier') or 'list'
        if kinds and s.get('tier') not in KINDS: bad.append(f'{where}: the kind of source is missing on {s.get("url")}')
        used.setdefault(site(s.get('url')), {}).setdefault(place, {}).setdefault(kind, where)

    for i, p in curated.items():
        for at, s in sources(p):
            row = at.split('.')[0]; only.setdefault((row, i), set()).add(s.get('tier'))
            source(f'{i} {at}', 'key' if row in KEY else 'other', s, True)
            if s.get('tier') == 'secondary':
                if row in KEY: bad.append(f'{i} {row}: rests on a shop, producer or wine guide: {s.get("url")}')
                else: weak.add(f'{i}.{row}')
        for k in ('age', 'decant'):
            r = p.get(k) or {}; t = r.get('text') or ''
            if t.startswith(GUIDE): n['guide'] += 1; guide(i, k, p); continue
            if t.startswith('General guide') and R['fixed'].get(f'{i}.{k}') != t: bad.append(f'{i} {k}: a general guide row that nobody reviewed: {t!r}')
            if not t.startswith('General guide') and any(site(s['url']) == 'winefolly.com' for s in r.get('src', [])): bad.append(f'{i} {k}: a general guide that is not labelled as one')
            for y in re.findall(r'(\d+)(?: or more)? years', t):
                if int(y) > 30 and R['long'].get(f'{i}.{k}') != t: bad.append(f'{i} {k}: {y} years, not on the reviewed list: {t!r}')
    for i, w in wines.items():
        pr = w.get('producers') or {}; lst = pr.get('list') or []; n['lists'] += bool(lst)
        note = f'{pr.get("selection_note") or ""} {pr.get("note") or ""}'
        names_seen, sites_seen = {}, {}
        for at, s in sources({k: v for k, v in w.items() if k != 'producers'}): source(f'{i} wines', 'other', s, False)
        for x in lst:
            s = x.get('source') or {}; source(f'{i}: {x.get("name")}', 'key', s, False)
            u, words = s.get('url') or '', f'{s.get("url")} {s.get("title")}'
            if u in dates:
                dated.add(u)
                if dates[u] not in words: bad.append(f'{i}: the year {dates[u]} in list_dates.json is nowhere on the source {u}')
            elif re.search(r'(?<!\d)20[0-4]\d(?!\d)', words): bad.append(f'{i}: the source shows a year that list_dates.json does not have: {u}')
            k = plain(x['name'])
            if k in names_seen and [names_seen[k], x['name']] not in R['two_producers']: bad.append(f'{i}: the same producer twice: {names_seen[k]} / {x["name"]}')
            names_seen[k] = x['name']
            web = x.get('website') or ''
            if web:
                if not web.startswith('https://') and web not in R['http']: bad.append(f'{i}: {x["name"]}: website is not https: {web}')
                k = site(web) + urlsplit(web).path.rstrip('/').lower()
                if k in sites_seen and sorted((sites_seen[k], x['name'])) not in R['shared_website']: bad.append(f'{i}: one website for two producers: {sites_seen[k]} / {x["name"]}')
                sites_seen[k] = x['name']
            if i in curated:
                y = [int(y) for y in re.findall(r'(?<!\d)(20[0-4]\d)(?!\d)', f'{s.get("url")} {s.get("title")}')]
                if y and max(y) <= DATED and not any(str(a) in note for a in y): bad.append(f'{i}: the list is from {max(y)} and does not say so')
                if site(s.get('url')).endswith(MAGAZINES) and not re.search(r'wine magazine.*20\d\d', note): bad.append(f'{i}: the list comes from a magazine and does not say so, with its year')

    for u in sorted(set(dates) - dated): bad.append(f'list_dates.json has a year for a source that no list uses: {u}')

    if '--site' in args:
        s = args[args.index('--site') + 1]
        if s not in used: sys.exit(f'{s} is not used anywhere')
        known[s] = {p: sorted(k) for p, k in sorted(used[s].items())}
        R['sites'] = dict(sorted(known.items())); REVIEWED.write_text(json.dumps(R, ensure_ascii=False, indent=1) + '\n', 'utf8')
        print('reviewed:', s, known[s]); return
    for s, places in used.items():
        for p, kinds in places.items():
            for k, where in kinds.items():
                if k not in known.get(s, {}).get(p, ()):
                    bad.append(f'{where}: {s or "no site"} as "{k}" source{" for keeping, decanting or producers" if p == "key" else ""} was never reviewed (see --site)')
    for r in sorted(weak - set(R['weak'])): bad.append(f'{r}: a new row that uses a shop, producer or wine guide')
    # R2 (ta-v10-214) HTTP gate: no new plain-http:// URLs in data/{curated,regions,wines,web} outside verified legacy hosts
    _KEEP_HTTP = {
        'www.w3.org', 'catalogoviti.politicheagricole.it', 'dspace.aua.gr', 'winesofroussillon.com',
        'www.andreperret.com', 'www.arpepe.com', 'www.chateau-climens.fr', 'www.chateaudangles.com',
        'www.costador.net', 'www.domaine-capmartin.com', 'www.domaine-faury.fr', 'www.domainebousquet.com',
        'www.domainejlchave.fr', 'www.domainelaulan.com', 'www.domainelesbruyeres.fr', 'www.fincalomasblancas.com',
        'www.galoupet.com', 'www.hirtzberger.com', 'www.lebensministerium.at', 'www.mccaycellars.com',
        'www.ninofranco.it', 'www.pech-redon.com', 'www.scacciadiavoli.it', 'www.stonier.com.au',
        'www.terrevieille.com', 'www.vallechiesa.it', 'www.vinhosbatalha.com.br', 'www.wdce.com.au',
    }
    for _dir in ('data/curated', 'data/regions', 'data/wines', 'data/web'):
        for _p in sorted((ROOT / _dir).glob('*.json')):
            if _p.name == 'tile_sites.json': continue
            for _u in re.findall(r'http://([A-Za-z0-9.-]+)', _p.read_text('utf8')):
                if _u.lower() not in _KEEP_HTTP:
                    bad.append(f'{_dir}/{_p.name}: unapproved plain http:// host {_u}')
    if bad:
        print(*bad[:40], sep='\n'); print(f'facts gate: {len(bad)} problems'); sys.exit(1)
    print(f'facts gate: {n["guide"]} guide rows match the reviewed figures and name every main grape; {n["sources"]} sources complete, {len(used)} sites reviewed; '
          f'{n["lists"]} producer lists without repeats, {len(dates)} of their sources with a year; {len(weak)} other rows still use a shop, producer or wine guide (reviewed list: {len(R["weak"])}), alone on ' + ', '.join(
              f'{sum(r == k and v == {"secondary"} for (r, _), v in only.items())} {w}' for k, w in (('food', 'food'), ('temp', 'temperature'), ('taste', 'taste'), ('glass', 'glass'))) + ' rows')


if __name__ == '__main__': main()
