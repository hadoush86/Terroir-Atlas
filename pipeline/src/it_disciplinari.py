"""Trim each Italian DOC/DOCG's permitted grapes to the varieties its own disciplinare names in article 2.

The permitted lists came from the product specifications in Candiago et al. (2022), which expand the clause
"altri vitigni idonei alla coltivazione nella Regione X" into the whole regional list. That makes a DOC such as
Bolgheri show 85 grapes. This step keeps only the varieties article 2 of the ministry's disciplinare actually
names, records the regional-varieties clause as a note, and keeps the article's own Italian text as the
proportion rules. Input: pipeline/raw/it_disciplinari/art2.json (see its _about). A report goes to
data/derived/it_disciplinari.json. Safe to run again: a trimmed list stays the same.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import glob
import json
import os
import re
import unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RD, GD = os.path.join(ROOT, 'data/regions'), os.path.join(ROOT, 'data/grapes')
SRC = {'url': 'https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/4625',
       'title': 'Disciplinari di produzione dei vini DOP (DOCG e DOC), article 2 (base ampelografica)',
       'publisher': "Ministero dell'agricoltura, della sovranità alimentare e delle foreste (MASAF)",
       'accessed': '2026-12-15', 'tier': 'official',
       'note': 'Text of article 2 saved as pipeline/raw/it_disciplinari/art2.json; consolidated versions as the ministry publishes them.'}
NOTE = ('Permitted grapes are the varieties article 2 of the disciplinare names. {clause}'
        'Main grapes as the single document lists them.')
CLAUSE = 'It also allows other varieties authorised for cultivation in {where} in a minor share, which are not listed here. '
FAMILY = ('It names {names} without the full variety name; the varieties of that family on this DOC\'s list in the EU single '
          'document are shown, marked as named that way. ')
LOOSE = 'It also names {names} without saying which variety, so {it} could not be matched to one grape. '
FAMILY_WORDS = ['malvasia', 'moscato', 'trebbiano', 'lambrusco', 'greco', 'vernaccia', 'grechetto', 'schiava', 'refosco', 'cabernet',
                'pinot', 'riesling', 'traminer', 'falanghina', 'tocai', 'bonarda', 'catarratto', 'canaiolo', 'cesanese', 'bombino']
# Italian register names (Registro nazionale delle varietà di vite) that VIVC shares between several varieties, so
# no unique-name rule can place them; each means one variety in Italian wine law.
IT_NAMES = {'chardonnay': 'chardonnay-blanc', 'pinot bianco': 'pinot-blanc', 'pinot grigio': 'pinot-gris', 'pinot nero': 'pinot-noir',
            'nero d avola': 'calabrese', 'inzolia': 'ansonica', 'insolia': 'ansonica', 'ansonica': 'ansonica',
            'traminer aromatico': 'gewuerztraminer', 'gewurztraminer': 'gewuerztraminer', 'riesling renano': 'riesling-weiss',
            'riesling italico': 'welschriesling', 'sauvignon': 'sauvignon-blanc', 'sauvignon blanc': 'sauvignon-blanc',
            'merlot': 'merlot-noir', 'muller thurgau': 'mueller-thurgau-weiss', 'moscato bianco': 'muscat-a-petits-grains-blancs',
            'moscato giallo': 'moscato-giallo', 'cabernet franc': 'cabernet-franc', 'cabernet sauvignon': 'cabernet-sauvignon',
            'petit verdot': 'verdot-petit', 'syrah': 'syrah', 'viognier': 'viognier', 'sylvaner': 'silvaner-gruen',
            'sylvaner verde': 'silvaner-gruen', 'kerner': 'kerner', 'grecanico dorato': 'garganega', 'grecanico': 'garganega',
            'tai': 'friulano'}  # Tai: the Veneto name for Friulano (ex Tocai) since 2007
# read by hand where article 2 names a variety by a local name the index cannot settle
MANUAL = {
    'it-casauria': {'keep': ['montepulciano'], 'principal': ['montepulciano'],
                    'note': 'Article 2 names Montepulciano, at least 90%. '},
    'it-greco-di-bianco': {'keep': ['malvasia-dubrovacka'], 'named_as': {'malvasia-dubrovacka': 'Greco bianco'},
                           'principal': ['malvasia-dubrovacka'], 'resolves': ['Greco Bianco'],
                           'note': 'Article 2 names Greco bianco, at least 95%; VIVC lists Greco di Bianco as a synonym of '
                                   'Malvasia Dubrovacka (VIVC 7266), so that variety is shown. '},
    'it-falanghina-del-sannio': {'keep': ['falanghina-flegrea'], 'named_as': {'falanghina-flegrea': 'Falanghina'},
                                 'note': 'Article 2 names Falanghina, at least 85%. VIVC splits that name into two varieties, '
                                         'Falanghina Beneventana and Falanghina Flegrea, and the rules do not say which. Only '
                                         'Falanghina Flegrea has a grape page here, so it is shown, marked as named Falanghina. '},
}
BERRY = {'bianco': {'blanc'}, 'bianca': {'blanc'}, 'nero': {'noir'}, 'nera': {'noir'}, 'rosso': {'noir', 'rouge'}, 'rossa': {'noir', 'rouge'},
         'rosa': {'rose', 'rouge'}, 'grigio': {'gris'}, 'giallo': {'blanc'}, 'gialla': {'blanc'}}
SHADES = {'bianco', 'bianca', 'nero', 'nera', 'rosso', 'rossa', 'rosa', 'grigio', 'giallo', 'gialla', 'aromatico', 'aromatica', 'gentile', 'puntinata'}
STYLE_WORDS = {'occhio di pernice', 'vin santo', 'vinsanto', 'passito', 'recioto', 'amarone'}
FILE_ALIASES = {'Casavecchia di Pontelatone': 'Casavecchia di Pomtelatone', 'Cinque Terre': 'Cinque Terre e Cinque Terre Sciacchetrà',
                'Colli Etruschi Viterbesi': 'Colli Etruschi Viterbese o Tuscia', 'Piave Malanotte': 'Piave Malanotte Malanotte del Piave disciplinare',
                'Ruchè di Castagnole Monferrato': 'Ruchè di Castagnole MonferratoDOCG disciplinare di produzione',
                'Sangue di Giuda': "Sangue di Giuda dell'Oltrepò Pavese"}
REGIONS = ['Valle d\'Aosta', 'Piemonte', 'Lombardia', 'Trentino', 'Alto Adige', 'Veneto', 'Friuli Venezia Giulia', 'Liguria',
           'Emilia-Romagna', 'Toscana', 'Umbria', 'Marche', 'Lazio', 'Abruzzo', 'Molise', 'Campania', 'Puglia', 'Basilicata',
           'Calabria', 'Sicilia', 'Sardegna']


def norm(s):
    s = re.sub(r"[\u2019\u2018'`]", ' ', s)  # Nero d'Avola, Nero d’Avola
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def key(s):
    s = re.sub(r'(?i)\b(docg?|disciplinare( di produzione)?)\b', ' ', s)
    return norm(s).replace(' ', '')


def file_keys(fname):
    parts = re.split(r'\s+o\s+|\s*[«»]\s*', fname)
    return {key(p) for p in parts if key(p)} | {key(fname)}


COLOURS = re.compile(r'\s+(bianc[oa]|ner[oa]|ross[oa]|blanc|noir|b|n|r)$')


def grape_index(raw):
    """Names to match. own(g): for a grape the area already permits, its names as the specification writes them,
    its VIVC prime name, the same without a colour word, and VIVC synonyms no other grape shares that are not
    everyday words in these texts (Colore, Nera). glob: for any other grape, only its VIVC prime name, when no
    other grape has that name and it is not an everyday word (Bianca, Montagna are also variety names)."""
    words = {}
    for v in raw.values():
        for w in set(norm(v).split()): words[w] = words.get(w, 0) + 1
    common = {w for w, n in words.items() if n >= 0.08 * len(raw)} | {'montagna', 'rosa', 'terlaner', 'bianca', 'nero'}
    family = {norm(x) for x in json.load(open(os.path.join(ROOT, 'pipeline/config/audit_fixes.json')))['generic_style_names']['names']}
    prime, stripped, syn = {}, {}, {}
    for path in glob.glob(os.path.join(GD, '*.json')):
        gid = os.path.basename(path)[:-5]
        if gid == 'index': continue
        g = json.load(open(path))
        n = norm(g.get('prime_name') or '')
        if len(n) >= 4: prime.setdefault(n, set()).add(gid)
        if len(COLOURS.sub('', n)) >= 4: stripped.setdefault(COLOURS.sub('', n), set()).add(gid)
        for x in (g.get('synonyms') or []):
            if isinstance(x, dict) and x.get('search', True):
                n = norm(x.get('name') or '')
                if len(n) >= 5 and n not in common: syn.setdefault(n, set()).add(gid)
    def compound(n, gids):  # 'pinot bianco chardonnay' holds two varieties' names; 'occhio di pernice' is a wine style
        w = n.split()
        if n in STYLE_WORDS: return True
        return any(' '.join(w[i:j]) in names_of and names_of[' '.join(w[i:j])] - gids and (j - i > 1 or w[i] not in common)
                   for i in range(len(w)) for j in range(i + 1, len(w) + 1) if j - i < len(w))
    names_of = {}
    for d in (prime, syn):
        for n, ids in d.items(): names_of.setdefault(n, set()).update(ids)
    syn = {n: ids for n, ids in syn.items() if not compound(n, ids)}
    by_gid = {}
    for d, kind in ((prime, 'p'), (stripped, 's'), (syn, 'y')):
        for n, ids in d.items():
            if len(ids) == 1 and n not in family and not (kind != 'p' and n in prime):
                by_gid.setdefault(next(iter(ids)), set()).add(n)
    family |= {'malvasia bianca', 'malvasia nera'}  # several VIVC varieties go by these in Italian rules
    by_gid = {k: {n for n in v if n not in family} for k, v in by_gid.items()}
    glob_names = {n: next(iter(ids)) for n, ids in prime.items() if len(ids) == 1 and n not in family and n not in common}
    glob_names.update({n: next(iter(ids)) for n, ids in syn.items()  # Pinot grigio, Pinot nero: unique two-word synonyms
                       if len(ids) == 1 and ' ' in n and n not in family and n not in prime and n not in glob_names})
    # every name of every grape, shared or not: a name that several VIVC varieties share can still single out
    # one variety among those the area's own specification lists (Inzolia, Pinot grigio)
    holders, names_by = {}, {}
    for d in (prime, stripped, syn):
        for n, ids in d.items():
            if n in family or n in common or n in STYLE_WORDS: continue
            for i in ids:
                holders.setdefault(n, set()).add(i); names_by.setdefault(i, set()).add(n)
    for n, gid in IT_NAMES.items():
        holders.setdefault(n, set()).add(gid); names_by.setdefault(gid, set()).add(n)
        glob_names[n] = gid
    return by_gid, glob_names, set(prime), family, set(prime) | set(syn) | set(stripped), holders, names_by


def spans(text, name, strict=False):
    out = []
    for m in re.finditer(r'(?<![a-z0-9])' + re.escape(name) + r'(?![a-z0-9])', text):
        if strict and re.search(r'(?:^|\s)(?:di|del|della|dei|d)\s$', text[max(0, m.start() - 6):m.start()]): continue
        before = text[max(0, m.start() - 100):m.start()]
        ex = list(re.finditer(r'esclusion|esclus[aeio]\b|eccezion|non\s+(?:possono|puo|e\s+ammess)', before))
        if ex and not re.search(r'\d', before[ex[-1].end():]): continue  # named only to be excluded
        out.append((m.start(), m.end()))
    return out


def where_clause(text):
    m = re.search(r'idone\w*\s+(?:alla\s+)?coltivazione\s+(.{0,200})', text, re.I | re.S)
    if not m: return None
    tail = re.sub(r'\s+', ' ', m.group(1))
    found = [r for r in REGIONS if re.search(re.escape(r).replace('\\ ', r'[\s-]*').replace('\\-', r'[\s-]*'), tail, re.I)]
    prov = []
    for pm in re.finditer(r"provinc\w+\s+(?:autonom\w+\s+)?d\w*\s+((?:[A-Z][\w']+)(?:\s+(?:e\s+)?d\w*\s+[A-Z][\w']+)*)", tail):
        prov += [x for x in re.split(r'\s+(?:e\s+)?d\w*\s+', pm.group(1)) if x]
    if prov: found.append(('the province of ' if len(prov) == 1 else 'the provinces of ') + ' and '.join(dict.fromkeys(prov)))
    found = list(dict.fromkeys(found))
    return ' and '.join(found) if found else 'the region'


def main():
    raw = json.load(open(os.path.join(ROOT, 'pipeline/raw/it_disciplinari/art2.json')))['texts']
    by_gid, glob_names, prime_names, family, all_names, holders, names_by = grape_index(raw)
    berry, raw_prime, hybrid, full_names = {}, {}, set(), {}
    for path in glob.glob(os.path.join(GD, '*.json')):
        try:
            gg = json.load(open(path)); gi = os.path.basename(path)[:-5]
            berry[gi] = gg.get('berry_colour'); raw_prime[gi] = gg.get('prime_name') or ''
            for nm in {norm(gg.get('prime_name') or '')} | {norm(x.get('name') or '') for x in gg.get('synonyms') or [] if isinstance(x, dict)}:
                full_names.setdefault(nm, set()).add(gi)
            o = gg.get('origin') or {}
            if gg.get('piwi') or gg.get('species_class') not in (None, 'vinifera') or o.get('breeder') or o.get('year_crossed'):
                hybrid.add(gi)  # bred crosses (Cabernet Cortis) and non-vinifera
        except (ValueError, AttributeError): pass
    fkeys = {}
    for f in raw:
        for k in file_keys(f): fkeys.setdefault(k, f)
    for name, f in FILE_ALIASES.items():  # archive file names with a typo or extra words
        if f in raw: fkeys.setdefault(key(name), f)
    report = {'_about': 'Italian DOC/DOCG permitted grapes trimmed to article 2 of each disciplinare (pipeline/src/it_disciplinari.py).',
              'source': SRC, 'trimmed': {}, 'not_matched': [], 'skipped': {}}
    for path in sorted(glob.glob(os.path.join(RD, 'it-*.json'))):
        r = json.load(open(path))
        if (r.get('classification') or {}).get('eu_type') != 'PDO': continue
        names = [r['name'].get('local') or ''] + [r['name'].get(x) for x in ('en', 'alt') if isinstance(r['name'].get(x), str)]
        f = next((fkeys[key(n)] for n in names if n and key(n) in fkeys), None)
        if not f:
            report['not_matched'].append(r['id']); continue
        g = r.get('grapes') or {}
        text = norm(raw[f])
        if 'ampelograf' not in text and 'varietal' not in text and 'vitign' not in text:
            report['skipped'][r['id']] = 'article 2 text has no variety list'; continue
        cand = set((g.get('permitted') or []) + (g.get('principal') or []))
        own = {gid: set(by_gid.get(gid, ())) for gid in cand}
        for gid, n in (g.get('spec_names') or {}).items():
            n = norm(n)
            if gid in own and len(n) >= 4 and n not in family:
                own[gid].add(n)
                x = COLOURS.sub('', n)  # Vermentino Nero must not take plain Vermentino
                if len(x) >= 4 and x not in prime_names and x not in family: own[gid].add(x)
        for gid in cand:  # a name no other candidate shares (VIVC may give it to varieties grown elsewhere)
            own[gid] |= {n for n in names_by.get(gid, ()) if not (holders.get(n, set()) & cand) - {gid}}
        amb = {norm(COLOURS.sub('', norm(u.get('name') or ''))) for u in (g.get('unresolved') or []) if 'ambiguous' in (u.get('why') or '')}
        own = {gid: {n for n in ns if n not in amb} for gid, ns in own.items()}  # e.g. Falanghina: two VIVC varieties share it
        gtext = text
        for n in names:  # the denomination's own name is not a grape (Vino Nobile di Montepulciano)
            if n: gtext = gtext.replace(norm(n), ' ' * len(norm(n)))  # same length, so offsets match text
        hits = {}
        for gid, ns in own.items():
            for n in ns: hits.setdefault(gid, []).extend(spans(text, n))
        tw = set(gtext.split())
        for n, gid in glob_names.items():
            if gid not in cand and n.split(' ', 1)[0] in tw: hits.setdefault(gid, []).extend(spans(gtext, n, strict=True))
        hits = {k: v for k, v in hits.items() if v}
        # drop a grape whose every mention sits inside a longer mention of another grape (Trebbiano in Trebbiano Toscano)
        keep = set()
        for gid, sp in hits.items():
            others = [s for o, osp in hits.items() if o != gid for s in osp]
            if any(not any(o[0] <= a and b <= o[1] and (o[1] - o[0]) > (b - a) for o in others) for a, b in sp):
                keep.add(gid)
        man = MANUAL.get(r['id'])
        if man: keep |= set(man['keep'])
        if not keep and not man:
            report['skipped'][r['id']] = 'no permitted grape named in article 2'; continue
        covered = [sp for gid in keep for sp in hits.get(gid, ())]
        def named(a, b):  # a family word followed by the rest of a variety's name (Malvasia puntinata) is not loose
            nxt = text[b:b + 60].split()
            return any(' '.join([text[a:b]] + nxt[:k]) in kept_names for k in (1, 2, 3, 4))
        kept_names = {n for gid in keep for n in own.get(gid, ())} | {n for n, gid in glob_names.items() if gid in keep}
        for gid in keep:
            try: kept_names |= {norm(x.get('name') or '') for x in json.load(open(os.path.join(GD, f'{gid}.json'))).get('synonyms') or [] if isinstance(x, dict)}
            except OSError: pass
        def phrase(a, b):
            nxt = text[b:b + 20].split()[:1]
            return text[a:b] + (' ' + nxt[0] if nxt and nxt[0] in SHADES else '')
        own_names = [norm(n) for n in names if n]
        def heading(a):  # 'Collina Torinese Malvasia:' names a wine type, not a grape
            return any(text[:a].rstrip().endswith(n) for n in own_names)
        loose = sorted({phrase(a, b) for w in FAMILY_WORDS for a, b in spans(text, w)
                        if not any(x <= a and b <= y for x, y in covered) and not named(a, b) and not heading(a)})
        loose = [x for x in loose if not any(y != x and y.startswith(x + ' ') for y in loose)]
        # a family named without the variety (Catarratto, Malvasia bianca): keep the members of that family on the area's
        # own list from the single document, filtered by berry colour where the rules give one, and say how they were named
        named_as, still = {}, []
        for x in loose:
            w = x.split()
            fam, shade = w[0], (w[1] if len(w) > 1 else None)
            members = [c for c in sorted(cand - keep - hybrid)  # a family word never stands for a modern bred cross
                       if any(n.split()[0] == fam for n in {norm(raw_prime.get(c, ''))} | {norm(v) for k, v in (g.get('spec_names') or {}).items() if k == c})
                       and (not shade or shade not in BERRY or berry.get(c) in BERRY[shade])]
            if members:
                for c in members: keep.add(c); named_as[c] = x.capitalize()
            elif shade and len(full_names.get(x, ())) == 1:  # Grechetto gentile: one VIVC variety has that whole name
                c = next(iter(full_names[x])); keep.add(c); named_as[c] = x.capitalize()
            elif not any(norm(raw_prime.get(c, '')).split()[:1] == [fam] for c in keep - hybrid):
                still.append(x)  # else the family's varieties are already named in full (Cabernet franc, Cabernet sauvignon)
        loose = still
        # unmatched names from the long regional list that article 2 does not name are not this DOC's grapes
        g['unresolved'] = [u for u in (g.get('unresolved') or []) if not isinstance(u, dict) or
                           re.search(r'(?<![a-z0-9])' + re.escape(COLOURS.sub('', norm(u.get('name') or '')) or '#') + r'(?![a-z0-9])', text)]
        if man:
            named_as.update(man.get('named_as', {}))
            loose = [x for x in loose if x.split()[0] not in ' '.join(man.get('named_as', {}).values()).lower()]
            if man.get('resolves'): g['unresolved'] = [u for u in (g.get('unresolved') or []) if u.get('name') not in man['resolves']]
            if man.get('principal'): g['principal'] = man['principal']
        old = g.get('permitted') or []
        new = [x for x in old if x in keep] + sorted(x for x in keep if x not in old)
        where = where_clause(raw[f])
        g['permitted'] = new
        if g.get('spec_names'): g['spec_names'] = {k: v for k, v in g['spec_names'].items() if k in new}
        if named_as: g['named_as'] = named_as
        else: g.pop('named_as', None)
        g['proportion_rules'] = {'text': re.sub(r'\s*\n\s*', ' ', raw[f]).strip(), 'lang': 'it'}
        fams = sorted(set(v for k, v in named_as.items() if not (man and k in man.get('named_as', {}))))
        g['note'] = NOTE.format(clause=(man.get('note', '') if man else '') + (CLAUSE.format(where=where) if where else '') + (FAMILY.format(
            names=' and '.join(', '.join(fams).rsplit(', ', 1))) if fams else '') + (LOOSE.format(
            names=' and '.join(', '.join(w.capitalize() for w in loose).rsplit(', ', 1)), it='it' if len(loose) == 1 else 'they') if loose else ''))
        if man and man.get('principal'):
            g['note'] = g['note'].replace('Main grapes as the single document lists them.', 'Main grape as article 2 names it.')
        g['sources'] = [s for s in (g.get('sources') or []) if s.get('url') != SRC['url']] + [SRC]
        r['grapes'] = g
        json.dump(r, open(path, 'w'), ensure_ascii=False, indent=1)
        open(path, 'a').write('\n')
        report['trimmed'][r['id']] = {'file': f, 'before': len(old), 'after': len(new),
                                      'removed': [x for x in old if x not in keep], 'added': [x for x in new if x not in old],
                                      'named_without_variety': loose, 'family_kept': named_as, 'main_grapes_not_in_article_2': [x for x in (g.get('principal') or []) if x not in keep], 'regional_clause': where}
    json.dump(report, open(os.path.join(ROOT, 'data/derived/it_disciplinari.json'), 'w'), ensure_ascii=False, indent=1)
    t = report['trimmed']
    print(len(t), 'trimmed;', sum(v['before'] for v in t.values()), '->', sum(v['after'] for v in t.values()), 'grape links;',
          len(report['not_matched']), 'not matched;', len(report['skipped']), 'skipped')


if __name__ == '__main__':
    main()
