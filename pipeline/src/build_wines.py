"""Build the 'Wines and producers' data (13 Dec 2026).

Inputs (copied from the research folder into pipeline/raw/wines/):
  styles/out*.json   styles and main grapes read from each EU single document
  producers*/*.json  producers confirmed on an official body's member list (passes 1 to 3)
  photos.json        free-licensed Commons photos found through Wikidata (optional)
Outputs:
  data/wines/<region>.json  loaded when a region page opens
  data/web/wines.json       {region: {s: styles, p: producers}}
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json, glob, os, re, shutil, unicodedata, ast

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(ROOT, 'pipeline/raw/wines')
OUT = os.path.join(ROOT, 'data/wines')
EU_NOTE = 'Not available: the EU register holds no single document (summary specification) for this name, so its wine styles cannot be read from an official text.'
US_NOTE = 'Not available: US wine-area rules set a boundary, not wine styles, so any colour or style may be made here.'
EU_PUB = 'European Commission, DG AGRI (eAmbrosia)'
SKIP_PRODUCERS = ('ar-',)  # Argentina first pass: names came from rating sheets, not a member list
KEEP_SECOND = ('ar-valle-de-uco',)
DROP = {'fr-madiran'}  # second-pass source site's publisher could not be confirmed as the appellation body  # second pass used Bodegas de Argentina's member list
GENERIC = 'A selection of well-known producers; each one is named on the official source shown under it.'
SELECTION = {  # where the source does not itself tie the producer to this region
    'za-': 'Wines of South Africa lists its members nationally, not by region, so that list does not confirm that each producer is in this region. Each one is on that list.',
    'ge-': "Georgia's National Wine Agency confirms each of these is a registered wine company; it does not confirm that each one makes this appellation's wine.",
    'fr-chateau-chalon': "The Jura wine council's directory covers all Jura appellations; it does not confirm that each estate makes Château-Chalon.",
    'fr-cote-rotie': "The appellation's own producer list gives surnames only; the full estate names shown here are not from that list.",
    'fr-bordeaux': 'The five red first growths of the 1855 classification, as Bordeaux-wide benchmarks. They also appear under their own communes.',
    'cl-': 'Named on Wines of Chile\'s official Wine Regions Map for this valley.',
}
WIDER = 'Each one is named on the official source shown under it, but that source covers a wider area than this region, so it does not confirm that each producer is in this region.'
COLOUR_SUFFIX = re.compile(r'\s+(B|N|G|Rs|Gr|RG|Rg|b|n|g)\.?$')
NO_LINK = {'findling', 'nerello cappuccio', 'senator'}  # VIVC synonyms we could not confirm for these names
KINDS = {'still', 'sparkling', 'semi-sparkling', 'fortified', 'sweet', 'dried-grape', 'late-harvest', 'noble-rot', 'flor', 'oxidative'}
COLOURS = {'red', 'white', 'rose', 'orange'}
WANT = {'B': {'blanc'}, 'N': {'noir'}, 'G': {'gris', 'rose'}, 'Gr': {'gris', 'rose'}, 'Rs': {'rose', 'rouge', 'gris'}, 'Rg': {'rouge', 'rose', 'gris'}}
COLWORD = {'B': ['blanc', 'bianco', 'blanca', 'weiss'], 'N': ['noir', 'nero', 'tinto', 'negro'], 'G': ['gris', 'grigio'], 'Gr': ['gris', 'grigio'],
           'Rs': ['roses', 'rose', 'rouges', 'rouge'], 'Rg': ['rouges', 'rouge', 'roses', 'rose']}

GREEK = [('αυ', 'av'), ('ευ', 'ev'), ('ου', 'ou'), ('θ', 'th'), ('χ', 'ch'), ('ψ', 'ps')] + list(zip('αβγδεζηικλμνξοπρσςτυφω', 'avgdeziiklmnxoprsstyfo'))

def norm(s):
    s = COLOUR_SUFFIX.sub('', s.strip())
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
    for a, b in GREEK: s = s.replace(a, b)
    s = re.sub(r'[\-_’\'.]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def nice(s):
    s = COLOUR_SUFFIX.sub('', s.strip())
    return s.title() if s.isupper() else s

PLAIN = {'red', 'white', 'rose', 'rosé', 'still', 'dry', 'wine', 'wines', 'and', 'sparkling', 'semi', 'sweet', 'fortified', 'orange'}

def label(en, colour, kinds):
    # drop an English label that only repeats the colour and kind tags shown beside it
    if not en: return None
    words = [w for w in re.split(r'[^a-zé]+', en.lower()) if w]
    return None if all(w in PLAIN for w in words) else en

def thumb(u):
    # Commons now returns thumbs on thumb.wikimedia.org with tracking parameters; the same file is served from upload.wikimedia.org
    return u and re.sub(r'^https://thumb\.wikimedia\.org/', 'https://upload.wikimedia.org/', u.split('?')[0])

CUT = re.compile(r'saved (single-document )?text|\[\.\.\.\]|breaks? off|cut (off|short)|is cut|stops (part|in|at|inside|before)|incomplete|truncat|text ends', re.I)
HEAD = re.compile(r'main.variety heading|main_grapes|main-grape list|heading .{0,40}empty|empty .{0,30}heading', re.I)

def tidy_note(t):
    if not t: return None
    out, cut, head = [], False, False
    for x in re.split(r'(?<=\.)\s+', t):
        if re.search(r'trimmed|full (single )?documents?|specs-sd|sd0|on disk', x, re.I):
            if re.search(r'no full|not on disk|no copy|not available', x, re.I): cut = True
            continue
        if CUT.search(x): cut = True; continue
        if HEAD.search(x): head = True; continue
        if re.search(r'PDF|layout|section \(|sub-heading|pdftotext|single document in the EU register|main-variety list|OIV-list|sd_text|official_wine_text', x, re.I): continue
        out.append(x)
    if head: out.append('The document gives no separate list of main grapes.')
    if cut: out.append('Our copy of the document is incomplete, so some styles or grapes may be missing here.')
    t = ' '.join(out).strip()
    return t or None

def main():
    grapes = json.load(open(os.path.join(ROOT, 'data/web/grapes.json')))
    gname = {}
    syn = {}
    for gid, v in grapes.items():
        gname.setdefault(norm(v[0]), gid)
        try:
            d = json.load(open(os.path.join(ROOT, f'data/grapes/{gid}.json')))
        except OSError:
            continue
        for n in [d.get('prime_name') or ''] + [x.get('name', '') for x in (d.get('synonyms') or []) if isinstance(x, dict) and x.get('search', True)]:
            if n: syn.setdefault(norm(n), set()).add(gid)
    for k, ids in syn.items():
        if len(ids) == 1: gname.setdefault(k, next(iter(ids)))
    # names the December 2026 audit matched to a grape (spellings, transliterations, VIVC synonyms)
    fix = json.load(open(os.path.join(ROOT, 'pipeline/config/audit_fixes.json')))
    for k, v in fix['aliases'].items():
        if os.path.exists(os.path.join(ROOT, f'data/grapes/{v}.json')): gname.setdefault(norm(k), v)
    scoped = {norm(k): v for k, v in fix['scoped_aliases'].items()}
    style_fix = {k: v for k, v in fix['style_grape_fixes'].items() if not k.startswith('_')}
    gidx = {g['id']: g for g in json.load(open(os.path.join(ROOT, 'data/grapes/index.json')))}
    FAMILY = set(fix['generic_style_names']['names'])  # family names that mean different grapes in different places
    NO_FAMILY = set(fix['generic_style_names']['never_guess'])
    extra = {}
    for fam, ids in fix['generic_style_names']['members'].items():
        for g in ids: extra.setdefault(g, set()).add(fam)
    def fam_names(gid):
        g = gidx.get(gid) or {}
        return {norm(x) for x in [g.get('name') or '', g.get('prime') or ''] if x} | extra.get(gid, set())
    photos = {}
    if os.path.exists(os.path.join(RAW, 'photos.json')):
        photos = {k: v for k, v in json.load(open(os.path.join(RAW, 'photos.json'))).items() if v}
    data = {}

    for f in sorted(glob.glob(os.path.join(RAW, 'styles/out*.json'))):
        for r in json.load(open(f)):
            rid = r['region_id']
            reg = json.load(open(os.path.join(ROOT, f'data/regions/{rid}.json')))
            local = {norm(v): k for k, v in ((reg.get('grapes') or {}).get('spec_names') or {}).items()}
            perm = [g for g in ((reg.get('grapes') or {}).get('permitted') or []) if g in gidx]
            def family(k, colour):
                # a family name (Malvasia, Moscato, Groppello) that fits exactly one grape this region permits,
                # by the grape's own name or the family members the audit lists
                c = [g for g in perm if any(x == k or x.startswith(k + ' ') for x in fam_names(g))]
                if colour in ('red', 'rose'):
                    c = [g for g in c if gidx[g].get('colour') != 'blanc'] or c
                elif colour == 'white':
                    c = [g for g in c if gidx[g].get('colour') != 'noir']
                return c[0] if len(c) == 1 else None
            def gref(n, colour=None):
                if f'{rid}|{norm(n)}' in style_fix:
                    return {'id': style_fix[f'{rid}|{norm(n)}'], 'name': nice(n)}
                gid = None
                for k in ([] if norm(n) in NO_LINK else [norm(n)] + [norm(x) for x in re.split(r'[,/]', n)]):
                    sc = scoped.get(k)
                    gid = local.get(k) or (sc['grape'] if sc and rid.startswith(tuple(sc['region_prefixes'])) else None)
                    if not gid and k in FAMILY:
                        gid = family(k, colour)  # never the namesake grape from another country
                    elif not gid:
                        gid = gname.get(k) or (family(k, colour) if k not in NO_FAMILY else None)
                    if gid: break
                m = re.search(r'\s(B|N|G|Gr|Rs|Rg|RG)\.?$', n.strip())
                if gid and m and gidx.get(gid, {}).get('colour') not in WANT[m.group(1).capitalize()]:
                    # the colour letter after the name ("grenache B", "pinot N") names another berry colour than the
                    # grape found: take the variety of that colour, or leave the name unlinked (audit 15 Dec 2026)
                    want, base = WANT[m.group(1).capitalize()], norm(n)
                    named = [gname.get(norm(base + ' ' + w)) or local.get(norm(base + ' ' + w)) for w in COLWORD[m.group(1).capitalize()]]
                    named = [c for c in named if c and gidx.get(c, {}).get('colour') in want]
                    alt = list(dict.fromkeys(c for c in sorted(syn.get(base, ())) if gidx.get(c, {}).get('colour') in want))
                    # the variety named with the colour word (Rs = roses, Rg = rouges in the French register), else one synonym
                    gid = named[0] if named else (alt[0] if len(alt) == 1 else None)
                return {'id': gid, 'name': nice(n)}
            note = r.get('note') or ''
            st = []
            for s in r.get('styles') or []:
                st.append({'name': s['name'], 'name_en': label(s.get('name_en'), s.get('colour'), s.get('kinds')),
                           'colour': s.get('colour') if s.get('colour') in COLOURS else None,
                           'kinds': [k for k in s.get('kinds') or [] if k in KINDS],
                           'grapes': [gref(g, s.get('colour')) for g in s.get('grapes') or []],
                           'grapes_rule': s.get('grapes_rule')})
                x = st[-1]  # no colour in the source, but every grape it names is white-berried: a white wine (audit 15 Dec 2026)
                if not x['colour'] and x['grapes'] and all(g['id'] and gidx.get(g['id'], {}).get('colour') == 'blanc' for g in x['grapes']) \
                        and not re.search(r'(?i)ros[eéè]|rosado|rosato|roze|rouge|rosso|tinto|rot|red|schiller|clarete', s['name'] + ' ' + (s.get('name_en') or '')):
                    x['colour'], x['colour_basis'] = 'white', 'grapes'
            mixed = bool(re.search(r'mixes its sub-headings|PDF layout', note))
            many = len(r.get('main_grapes') or []) > 20  # a long list is the full permitted list, not the main grapes
            main_g = [] if mixed or many else [gref(g) for g in r.get('main_grapes') or []]
            notes = [tidy_note(note)]
            if r.get('styles_omitted'):
                notes.append(f"The specification names about {r['styles_omitted']} more styles that are not listed here.")
            if r.get('language') and r['language'] != 'en' and st:
                notes.append('Style names are as the specification gives them; the English labels and grape rules are our translation.')
            src = [{'url': r['source_url'], 'title': r.get('source_title') or 'Single document, EU register', 'publisher': EU_PUB,
                    'accessed': '2026-12-13', 'tier': 'official'}] if r.get('source_url') else []
            data.setdefault(rid, {})['styles'] = {
                'list': st, 'main_grapes': main_g,
                'note': ' '.join(x for x in notes if x) or ((US_NOTE if rid.startswith('us-') else EU_NOTE) if not st else None),
                'sources': src}

    merged = {}  # region -> (producers, notes); second pass adds to the first, never repeats a name
    for f in sorted(glob.glob(os.path.join(RAW, 'producers/*.json'))) + sorted(glob.glob(os.path.join(RAW, 'producers2/*.json'))) + sorted(glob.glob(os.path.join(RAW, 'producers3/*.json'))) + sorted(glob.glob(os.path.join(RAW, 'producers4/*.json'))):
        second = '/producers2/' in f or '/producers3/' in f or '/producers4/' in f
        fourth = '/producers4/' in f  # fourth pass confirmed Madiran's publisher (IVSO)
        for r in json.load(open(f)):
            rid = r['region_id']
            if (rid in DROP and not fourth) or (rid.startswith(SKIP_PRODUCERS) and not (second and rid in KEEP_SECOND)): continue
            ps, notes = merged.setdefault(rid, ([], []))
            names = {norm(p['name']) for p in ps}
            ps.extend(p for p in r.get('producers') or [] if norm(p['name']) not in names)
            if r.get('producers') and r.get('note'): notes.append(r['note'])
    for rid, (ps, notes) in merged.items():
            if not ps: continue
            r = {'producers': ps}
            wider = any(re.search(r'\b(is|are) ours\b|our (own )?(choice|pick)|national|statewide|province-wide|not split by region|does not (mark|say)|covers (all|every|several)', n, re.I) for n in notes)
            lst = []
            for p in r['producers'][:5]:
                ph = photos.get(f"{rid}|{p['name']}")
                lst.append({'name': p['name'],
                            'website': p['website'] if p.get('website') and p.get('website_checked') else None,
                            'photo': ph and {'src': thumb(ph.get('src')), **{k: ph.get(k) for k in ('w', 'h', 'author', 'licence', 'licence_url', 'source_url')},
                                             'alt': (ph.get('description') or '').split('\n')[0].strip() or f"Photo of {p['name']}"},
                            'source': {'url': p['source_url'], 'title': p.get('source_title'), 'publisher': p.get('source_publisher'), 'accessed': p.get('accessed')}})
            sel = GENERIC if rid == 'za-stellenbosch' else next((v for k, v in SELECTION.items() if rid == k or (k.endswith('-') and rid.startswith(k))), None)  # Stellenbosch has its own wine-route list
            sel = sel or (WIDER if wider or rid in ('fr-corton-charlemagne', 'it-verdicchio-dei-castelli-di-jesi') else GENERIC)
            data.setdefault(rid, {})['producers'] = {'list': lst, 'selection_note': sel,
                'note': f'Only {len(lst)} could be confirmed on an official list so far.' if len(lst) < 5 else None}

    # December 2026 audit: say plainly where no official producer list could be found (pipeline/config/audit_fixes.json)
    for rid, why in json.load(open(os.path.join(ROOT, 'pipeline/config/audit_fixes.json'))).get('producers_not_available', {}).items():
        if rid.startswith('_') or (data.get(rid, {}).get('producers') or {}).get('list'):
            continue
        data.setdefault(rid, {})['producers'] = {'list': [], 'note': why}

    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    index = {}
    for rid, w in sorted(data.items()):
        w = {'id': rid, **w}
        json.dump(w, open(os.path.join(OUT, f'{rid}.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
        index[rid] = {'s': len((w.get('styles') or {}).get('list') or []), 'p': len((w.get('producers') or {}).get('list') or [])}
    json.dump(index, open(os.path.join(ROOT, 'data/web/wines.json'), 'w'), separators=(',', ':'))
    print(len(index), 'regions;', sum(v['s'] > 0 for v in index.values()), 'with styles;', sum(v['p'] > 0 for v in index.values()),
          'with producers;', sum(v['p'] for v in index.values()), 'producers;',
          sum(1 for w in data.values() for p in (w.get('producers') or {}).get('list', []) if p['photo']), 'photos')

if __name__ == '__main__':
    main()
