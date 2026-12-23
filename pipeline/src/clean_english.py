"""Clear English for the official texts, in place of machine translation (from ta-v10-110).

The summaries are written by hand from the original text of each page, one file per batch in pipeline/text/clean/*.txt:
  ## region-id            the page
  w: / l: / g:            a paragraph of the wine text, the land text, the grape-share rules
  same w: other-id        the original is the same as that of another page, so the English is too
  cutw: / cutl: a ||| b   a flattened table in the original runs from regex a up to regex b ($ = the end)
  +num w: 12, 14          figures in the English that the check below cannot find in the original, looked at by hand
  def NAME: text          a sentence used on several pages, written as {NAME}
Every figure in the English must stand in the original of that page, or the run stops. Safe to run again.
Only the pages named in pipeline/text/clean/releases.list are written (18 a release at most); --check looks at all of them and writes nothing.
Usage: python3 pipeline/src/clean_english.py [--check] ; it ends with the number of pages that still hold machine English.
"""
import html
import collections, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'pipeline/text/clean'
OUT = '[table of figures left out]'
KEY = {'w': 'wine', 'l': 'link', 'g': 'grapes'}
WORDS = {'un': 1, 'une': 1, 'deux': 2, 'trois': 3, 'quatre': 4, 'cinq': 5, 'six': 6, 'sept': 7, 'huit': 8, 'neuf': 9, 'dix': 10, 'onze': 11, 'douze': 12, 'treize': 13, 'quatorze': 14, 'quinze': 15,
         'quinzaine': 15, 'vingt': 20, 'vingtaine': 20, 'trentaine': 30, 'trente': 30, 'quarantaine': 40, 'quarante': 40, 'cinquantaine': 50, 'cinquante': 50, 'soixantaine': 60, 'centaine': 100, 'cent': 100, 'dizaine': 10, 'douzaine': 12, 'mille': 1000,
         'uno': 1, 'due': 2, 'tre': 3, 'quattro': 4, 'cinque': 5, 'sei': 6, 'sette': 7, 'otto': 8, 'nove': 9, 'dieci': 10, 'dos': 2, 'tres': 3, 'cuatro': 4, 'cinco': 5, 'seis': 6, 'siete': 7, 'ocho': 8, 'nueve': 9, 'diez': 10}
ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}


def roman(s):
    n = 0
    for a, b in zip(s, s[1:] + ' '):
        v = ROMAN[a]
        n += -v if ROMAN.get(b, 0) > v else v
    return n


def figures(t, original=False):
    """Set of numbers in a text, whatever its way of writing decimals and thousands."""
    out = set()
    if original:
        for m in re.finditer(r'\b[IVXLCDM]+(?=\b|ème|e\b|er)', t):
            out.add(float(roman(m[0])))
        for m in re.finditer(r'\b[ivx]{2,}(?=\b|ème|e\b)', t):
            out.add(float(roman(m[0].upper())))
        for w in re.findall(r'[a-zà-ÿ]+', t.lower()):
            if w in WORDS:
                out.add(float(WORDS[w]))
    t2 = re.sub(r'(?<=\d)[ \u00a0\u202f\u2009](?=\d{3}(?!\d))', '', t)
    for s in {t, t2}:
        for m in re.finditer(r'\d+(?:[.,’\']\d+)*', s):
            x = m[0]
            c = [x.replace(',', '')] if not original else [re.sub(r"[.,’']", '', x), x.replace(',', '.'), re.sub(r"[.’']", '', x).replace(',', '.'), x.replace(',', '')]
            for y in c:
                try:
                    out.add(float(y))
                except ValueError:
                    pass
            if original:
                for y in re.findall(r'\d+', x):
                    out.add(float(y))
    return out


def parse():
    pages, defs = {}, {}
    for f in sorted(SRC.glob('*.txt')):
        cur = None
        for n, line in enumerate(f.read_text().splitlines(), 1):
            line = line.strip()
            if not line or line.startswith('#!'):
                continue
            where = f'{f.name}:{n}'
            if line.startswith('def '):
                k, v = line[4:].split(':', 1)
                defs[k.strip()] = re.sub(r'\{(\w+)\}', lambda x: defs[x[1]], v.strip())   # a shared sentence may hold others
            elif line.startswith('## '):
                cur = pages.setdefault(line[3:].strip(), {'t': collections.defaultdict(list), 'cut': [], 'num': collections.defaultdict(set), 'same': {}, 'where': where})
            else:
                m = re.match(r'(same [wlg]|\+num [wlg]|cut[wlg]|[wlg]):\s*(.+)$', line)
                if not m:
                    sys.exit(f'{where}: cannot read this line: {line[:60]}')
                k, v = m.groups()
                if k in KEY:
                    cur['t'][k].append(re.sub(r'\{(\w+)\}', lambda x: defs[x[1]], v))
                    if '{' in cur['t'][k][-1]:
                        sys.exit(f'{where}: a shared sentence was not filled in')
                elif k.startswith('same'):
                    cur['same'][k[-1]] = v.strip()
                elif k.startswith('+num'):
                    cur['num'][k[-1]] |= {float(x.replace(',', '')) for x in v.split(', ')}
                else:
                    cur['cut'].append((k[-1], *[x.strip() for x in v.split('|||')], where))
    return pages


GRHEAD = r'(?:RÈGLES|REGLES) DE PROPORTION|COULEURS? DES VINS|AOC / COULEUR'
# flattened tables found on many pages: from the first pattern up to the second
TABLES = [(r'[tT]eneur maximale en sucres [cC]ouleur des vins fermentescibles', r'(?:[a-z]\) ?-? ?)?-?Les teneurs en acidité'),
          (r'Paramètres analytiques Vins blancs Vins rouges', r'-?Les normes analytiques|Les teneurs en acidité'),
          (r'Param[èe]tre analytique Teneur Teneur', r'-?Les teneurs en acidité|-?Les normes analytiques'),
          (r'Caractéristiques analytiques générales Titre alcoométrique', r'$')]


def untable(t):
    for a, b in TABLES:
        t['original'] = re.sub(rf'(?:{a}).*?(?={b})', OUT + ' ', t['original'], flags=re.S)


norm = lambda s: re.sub(r'\W+', '', html.unescape(s).lower())


def released():
    out = {}
    for line in (SRC / 'releases.list').read_text().splitlines():
        if line.strip() and not line.startswith('#'):
            v, ids = line.split(':')
            for x in ids.split():
                if x in out:
                    sys.exit(f'releases.list: {x} stands twice')
                out[x] = v
    for v, n in collections.Counter(out.values()).items():
        if n > 90:
            sys.exit(f'releases.list: {v} has {n} pages, more than 90')
    return out


LAND = json.loads((ROOT / 'pipeline/config/land_originals.json').read_text())


def main():
    check = '--check' in sys.argv
    pages, bad, done = parse(), [], collections.Counter()
    load = lambda r: json.loads((ROOT / f'data/regions/{r}.json').read_text())
    for rid, p in pages.items():
        for k, other in p['same'].items():
            if norm(load(rid)['official_texts'][KEY[k]]['original']) != norm(load(other)['official_texts'][KEY[k]]['original']):
                bad.append(f"{p['where']} {rid}: the original of {KEY[k]} is not the same as on {other}")
            p['t'][k] = pages[other]['t'][k]
    live = released()
    bad += [f'releases.list: no text for {x}' for x in live if x not in pages]
    for rid, p in pages.items():
        if not check and rid not in live:
            continue
        path = ROOT / f'data/regions/{rid}.json'
        raw = path.read_text()
        d = json.loads(raw)
        for k, paras in p['t'].items():
            if k == 'l' and rid in LAND and 'link' not in d.get('official_texts', {}):   # the stored extract had no land section: take it from the official document
                d.setdefault('official_texts', {})['link'] = json.loads(json.dumps(LAND[rid]))
            t = d['grapes'].get('proportion_rules') if k == 'g' else d.get('official_texts', {}).get(KEY[k])
            if not t:
                bad.append(f"{p['where']} {rid}: no {KEY[k]} text to replace")
                continue
            if k == 'g' and 'original' not in t:
                t['original'] = t['text']
            full = t['original'] = html.unescape(t['original'])
            for kk, a, b, where in p['cut']:
                if kk != k or OUT in t['original']:
                    continue
                o = t['original']
                m = re.search(a, o)
                e = None if not m else len(o) if b == '$' else (lambda x: x and m.start() + 1 + x.start())(re.search(b, o[m.start() + 1:]))
                if not m or not e:
                    bad.append(f'{where} {rid}: the table to leave out was not found')
                    continue
                t['original'] = (o[:m.start()] + OUT + ' ' + o[e:]).strip()
            if k == 'w':
                untable(t)
            if k == 'g' and OUT not in t['original']:
                m = re.search(GRHEAD, t['original'])
                if m:
                    t['original'] = (t['original'][:m.start()] + OUT).strip()
            text = '\n\n'.join(paras)
            if OUT not in full:   # figures of a table left out in an earlier run cannot be checked again
                miss = figures(text) - figures(full, True) - p['num'][k]
                if miss:
                    bad.append(f"{p['where']} {rid} {k}: not in the original: {sorted(miss)}")
            lost = figures(full) - figures(text, True) - p['num'][k] - {1.0, 2.0}
            if lost and '--omitted' in sys.argv and k == 'w':   # a list to read, not an error: figures of the original the English leaves out
                print(rid, k, 'left out:', sorted(lost))
            src = t['original'].rstrip()
            t.update(text=text, translated_by='editorial', **({'summary': True, 'machine_translated': True} if k != 'g' else {}))
            if src.endswith(('…', '...')):
                t['cut_short'] = True
            for x in t.get('sources', []):
                if x.get('note'):
                    x['note'] = re.sub(r'Machine translation \(Argos Translate, offline\) of', 'Summed up in English for this atlas from', x['note'])
            done[k] += 1
        w = d.get('official_texts', {}).get('wine')
        if w and 'w' not in p['t'] and w.get('original'):   # the English was clean already, the original may still hold a table
            untable(w)
        if d.get('grapes', {}).get('roles') and 'g' in p['t']:   # rows of a flattened table: the same name twice, cut-off names
            for role in d['grapes']['roles']:
                for part in ('principal', 'complementary', 'accessory', 'other'):
                    seen, keep = set(), []
                    for x in role.get(part) or []:
                        x['name'] = re.sub(r'\s+(?:B|N|G|Rs)?\s*\((?:dénommé.*)?$', '', x['name'])
                        if x['name'].lower() not in seen:
                            seen.add(x['name'].lower())
                            keep.append(x)
                    if part in role:
                        role[part] = keep
        if not check:
            path.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
    if bad:
        print('\n'.join(bad))
        sys.exit(f'{len(bad)} problems')
    left = collections.Counter()
    for f in (ROOT / 'data/regions').glob('*.json'):
        d = json.loads(f.read_text())
        if isinstance(d, dict) and any(isinstance(t, dict) and t.get('translated_by') == 'argos' for t in (d.get('official_texts') or {}).values()):
            left[d['id'][:2]] += 1
    print('written:', dict(done), '| pages with machine English left:', sum(left.values()), dict(left.most_common()))


if __name__ == '__main__':
    main()
