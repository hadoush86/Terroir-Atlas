#!/usr/bin/env python3
"""Polish pass, step P5 (ta-v10-146): labels, spacing and main grapes. Safe to run again: a second run changes nothing.

1. data/somm: texts that spec_sommelier.py cut at a fixed length ("Cabernet Sa…") get their full wording back from
   pipeline/content/spec_layer, the reading they were made from. Nothing is written by hand.
2. data/regions grapes: register names lose their capitals and colour code ("CABERNET FRANC N." -> "Cabernet Franc").
   Where two grapes of one page would then read the same, the colour is kept in words.
3. data/regions grapes.roles of French pages where the cahier's table had been read out of order: rebuilt per wine from
   the shares in data/somm, which rest on the same cahier.
4. US boundary texts: &#39; back to an apostrophe, hard line breaks inside a sentence closed.
5. Main grapes: where a page's own official shares name the grape(s) the wines must be made from, those lead the list.
6. Single fixes (credits, repeated word)."""
import collections, glob, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
REG, SOMM = ROOT / 'data/regions', ROOT / 'data/somm'
done = collections.Counter()


def load(p):
    raw = p.read_text(encoding='utf-8')
    return raw, json.loads(raw)


def save(p, raw, d, tight=False):
    new = json.dumps(d, ensure_ascii=False, **({'separators': (',', ':')} if tight else {'indent': 1})) + ('\n' if raw.endswith('\n') else '')
    if new != raw:
        p.write_text(new, encoding='utf-8')
        done['files'] += 1


# ---------------------------------------------------------------- 1. cut texts
full = collections.defaultdict(set)


def strings(x, out):
    if isinstance(x, str):
        out.add(re.sub(r'\s+', ' ', x).strip())
    elif isinstance(x, (dict, list)):
        for v in (x.values() if isinstance(x, dict) else x):
            strings(v, out)


for f in sorted(glob.glob(str(ROOT / 'pipeline/content/spec_layer/*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    for it in d if isinstance(d, list) else []:
        strings(it, full[it['id']])


def restore(x, rid):
    if isinstance(x, dict):
        return {k: restore(v, rid) for k, v in x.items()}
    if isinstance(x, list):
        return [restore(v, rid) for v in x]
    if isinstance(x, str) and x.endswith('…') and len(x) >= 79:
        c = sorted((s for s in full[rid] if s.startswith(x[:-1]) and len(s) > len(x)), key=len)
        if c:
            done['cut texts'] += 1
            return c[0]
    return x


for p in sorted(SOMM.glob('*.json')):
    raw, d = load(p)
    n = restore(d, p.stem)
    if n != d:
        save(p, raw, n, tight='\n ' not in raw)

# ---------------------------------------------------------------- 2. register names
CODE = re.compile(r'\s+(N|B|G|Rs|RS|Rg|n|b|g|rs)\.{0,2},*$')
WORD = {'n': 'black', 'b': 'white', 'g': 'grey', 'rs': 'pink', 'rg': 'red'}
SMALL = {'di', 'dal', 'a', 'del', 'della', 'dei', 'da', 'de', 'e', 'o', 'y', 'la', "dell'", 'al'}
FIX = {'Muller Thurgau': 'Müller Thurgau', "Montu'": 'Montù', "Giro'": 'Girò', 'Tramín Cervený': 'Tramín červený', 'Rieslin Renano': 'Riesling Renano', 'Rieslin renano': 'Riesling Renano',
       'Cabernet Souvignon': 'Cabernet Sauvignon'}


def title(s):
    out = []
    for i, w in enumerate(s.lower().split(' ')):
        m = re.match(r"(d|dell|l)'(.+)", w)
        if m:
            w = m[1] + "'" + m[2][:1].upper() + m[2][1:]
        elif i == 0 or w not in SMALL:
            w = w[:1].upper() + w[1:]
        out.append(w)
    return ' '.join(out).replace('N.1', 'n. 1')


def clean(s):
    n = CODE.sub('', s).strip().strip(',').strip()
    if re.search(r'[A-Z]{3}', n) and n == n.upper() and re.fullmatch(r"[A-ZÀ-Ý0-9 .,'\-]+", n):
        n = title(n)
    n = re.sub(r' (Di|Del|Della|Dal|De)(?= )', lambda q: q[0].lower(), n)
    n = FIX.get(n, n).replace('Vernaccia di S Gimignano', 'Vernaccia di San Gimignano')
    if n.count('(') > n.count(')'):
        n += ')'
    return n[:1].upper() + n[1:]


def names(g):
    for key in ('spec_names', 'named_as'):
        m = g.get(key)
        if not m:
            continue
        new = {k: clean(v) for k, v in m.items()}
        same = collections.Counter(v.lower() for v in new.values())
        for k, v in m.items():
            c = CODE.search(v)
            if same[new[k].lower()] > 1 and c and len({CODE.search(m[j])[1].lower() if CODE.search(m[j]) else '' for j in m if new[j].lower() == new[k].lower()}) > 1:
                new[k] += f' ({WORD[c[1].lower()]})'
            done['names'] += new[k] != v
        g[key] = new
    for key in ('principal_unresolved', 'unresolved'):
        out = []
        for x in g.get(key) or []:
            v = x['name'] if isinstance(x, dict) else x
            if re.fullmatch(r'(spumanti di )?qualità\)', v):      # a heading of the list, not a grape
                done['not a grape'] += 1
                continue
            n = clean(v)
            done['names'] += n != v
            x = {**x, 'name': n} if isinstance(x, dict) else n
            if x not in out:
                out.append(x)
        if key in g:
            g[key] = out


# ---------------------------------------------------------------- 3. French grape roles
ROLES = ('fr-banyuls fr-bourgogne-mousseux fr-collioure fr-coteaux-varois-en-provence fr-cotes-du-roussillon-villages fr-cotes-du-roussillon '
         'fr-fiefs-vendeens fr-maury fr-patrimonio fr-saint-mont fr-touraine fr-vin-de-savoie').split()
EN = [('Vins tranquilles rouges et rosés', 'still red and rosé wines'), ('Vins tranquilles blancs', 'still white wines'), ('vins doux naturels', 'fortified wines,'), ('vins tranquilles', 'still wines'), ('ambré ou blanc', 'amber or white'), ('ambré / blanc', 'amber or white'),
      ('grenat / tuilé', 'garnet or tawny'), ('vins rouges et rosés', 'red and rosé wines'), ('vins rouges', 'red wines'), ('vins rosés', 'rosé wines'),
      ('vins blancs mousseux', 'sparkling white wines'), ('vins blancs', 'white wines'), ('traditionnel', 'traditional'),
      ('vins mousseux ou pétillants blancs ou rosés', 'sparkling or semi-sparkling white or rosé wines'), ('rouges et rosés', 'red and rosé'), (' blancs', ' white'),
      ('tranquilles, mousseux, primeur ou nouveau', 'still, sparkling, primeur or nouveau'), ('(indication « gamay »)', '(label term “gamay”)'),
      ('primeur / nouveau', 'primeur or nouveau')]
byname = {}
for p in sorted(REG.glob('fr-*.json')):
    d = json.loads(p.read_text(encoding='utf-8'))
    for r in (d.get('grapes') or {}).get('roles') or []:
        for k in ('principal', 'complementary', 'accessory', 'other'):
            for x in r.get(k) or []:
                if x.get('id') and not re.search(r'[«»;:(]', x['name']):
                    byname.setdefault(x['name'].lower().replace('-', ' '), x['id'])
byname.update({'pinot': 'pinot-noir', 'césar': 'cesar', 'muscat petits grains': 'muscat-a-petits-grains-blancs', 'muscat à petits grains': 'muscat-a-petits-grains-blancs',
               'tibouren': 'tibouren', 'ugni blanc': 'trebbiano-toscano', 'mondeuse blanche': 'mondeuse-blanche', 'orbois': 'arbois-blanc', 'meunier': 'pinot-meunier',
               'velteliner rouge précoce': 'veltliner-fruehrot', "roussette d'ayze": 'roussette-d-ayze', 'étraire de la dui': 'etraire-de-la-dui', 'chasselas': 'chasselas-blanc',
               'tourbat': 'tourbat', 'servanin': 'servanin', 'joubertin': 'joubertin', 'molette': 'molette', 'verdesse': 'verdesse'})


def roles(rid, g):
    s = json.loads((SOMM / f'{rid}.json').read_text(encoding='utf-8'))
    out = []
    for x in s['shares']:
        w = x['wine']
        for a, b in EN:
            w = re.sub(re.escape(a), b, w, flags=re.I)
        w = re.sub(r'« ([^»]+) »', r'\1', w)
        row = {'wine': x['wine'], 'wine_en': w[:1].lower() + w[1:] if re.match(r'(Vins|Still|White|Red|Ros|Sparkling|Ambr|Amber)', w) else w}
        for q in x['grapes']:
            nm = q['name'].replace('’', "'")
            nm = re.sub(r'\s*\(.*?\)', '', nm)
            code = CODE.search(nm)
            nm = CODE.sub('', nm).strip()
            if nm.lower() == 'mondeuse' and code and code[1] == 'B':
                nm = 'Mondeuse blanche'
            e = {'name': nm[:1].upper() + nm[1:]}
            i = byname.get(nm.lower().replace('-', ' '))
            if i and i in g['permitted']:
                e['id'] = i
            else:
                done[f'no id: {rid} {nm}'] += 1
            role = q.get('role') or ('principal' if len(x['grapes']) == 1 or (q.get('min') or 0) >= 50 else 'other')
            row.setdefault(role, []).append(e)
        out.append(row)
    return out


# ---------------------------------------------------------------- 5. main grapes from the page's own official shares
FIRST = {   # these lead the main list; the rest keeps its order
    'it-carso': ['terrano'], 'it-friuli-latisana': ['friulano', 'merlot-noir'], 'it-garda-colli-mantovani': ['merlot-noir', 'cabernet-sauvignon', 'garganega'],
    'it-modena': ['lambrusco-grasparossa', 'lambrusco-salamino', 'lambrusco-di-sorbara'], 'it-colli-maceratesi': ['maceratino', 'sangiovese'],
    'it-monreale': ['catarratto-bianco-lucido', 'perricone', 'syrah'], 'it-salaparuta': ['calabrese', 'catarratto-bianco-lucido'], 'it-lizzano': ['negro-amaro'],
    'it-controguerra': ['montepulciano', 'trebbiano-toscano'], 'it-corti-benedettine-del-padovano': ['merlot-noir', 'friulano', 'moscato-giallo'],
    'it-grance-senesi': ['sangiovese', 'trebbiano-toscano', 'malvasia-bianca-lunga'], 'it-greco-di-tufo': ['greco'], 'it-frascati-superiore': ['malvasia-bianca-di-candia', 'malvasia-del-lazio'],
    'it-malvasia-di-casorzo-d-asti': ['malvasia-di-casorzo'], 'it-terre-tollesi': ['montepulciano', 'pecorino', 'passerina'], 'it-rosso-di-cerignola': ['uva-di-troia', 'negro-amaro']}
LEAD = {    # the shares cover every wine of the page: only these are shown as main grapes at a glance
    'it-greco-di-tufo': ['Greco'], 'it-frascati-superiore': ['Malvasia Bianca di Candia', 'Malvasia del Lazio'], 'it-malvasia-di-casorzo-d-asti': ['Malvasia di Casorzo'],
    'it-bianchello-del-metauro': ['Bianchello (Biancame)'], 'it-terre-tollesi': ['Montepulciano', 'Pecorino', 'Passerina'], 'it-rosso-di-cerignola': ['Uva di Troia', 'Negroamaro']}

AGR = ('a permission text stood as the name; the page of the picture carries it', 'agronomu.com (Übersetzung;)Die Verwendung aller auf der Website veröffentlichten Materialien ist gestattet, sofern der Link zu agronomu.com bereitgestellt wird ', 'agronomu.com')
UNK = ('credit repeated by Commons', 'Unknown authorUnknown author', 'Unknown author')
CONC = ('credit repeated by Commons', 'UnknownUnknown ;', 'Unknown;')
ONE = {     # file under data/: (why, as it stood, as it reads now)
    'regions/za-hemel-en-aarde-valley': [('word repeated', 'The first modern vines went in in 1976', 'The first modern vines were planted in 1976')],
    'regions/fr-languedoc': [('the sentence is about the rosés', 'Rosés are bright, tasty and round. Syrah, Cinsaut and Grenache are the main grapes.',
                              'Rosés are bright, tasty and round, made mainly from Syrah, Cinsaut and Grenache.')],
    'typical/us-crystal-springs-of-napa-valley': [('space', 'Crystal Springs of Napa Valley .', 'Crystal Springs of Napa Valley.')],
    'regions/fr-champagne': [('colour codes', 'Arbane B, Chardonnay B, Meunier N, Petit Meslier B, Pinot Blanc B, Pinot Gris G and Pinot Noir N.', 'Arbane, Chardonnay, Meunier, Petit Meslier, Pinot Blanc, Pinot Gris and Pinot Noir.'),
                             ('colour codes', 'Voltis B since 2023, Orellis B and Serelis B since', 'Voltis since 2023, Orellis and Serelis since')],
    'wines/it-erbaluce-di-caluso': [('colour code', 'lists Erbaluce B. as', 'lists Erbaluce as')],
    'wines/es-dehesa-del-carrizal': [('loose bracket', "as a second '5)'", 'as a second number 5')],
    'somm/it-ansonica-costa-dell-argentario': [('colour code', '"Ansonica B."', '"Ansonica"')],
    'somm/it-calosso': [('colour code', '"Gamba Rossa N. (Imperatrice', '"Gamba Rossa (Imperatrice')],
    'somm/it-colli-tortonesi': [('colour code', '"Riesling Renano B."', '"Riesling Renano"')],
    'somm/it-rubino-di-cantavenna': [('colour code', '"Barbera N."', '"Barbera"'), ('colour code', '"Grignolino N. e Freisa N."', '"Grignolino and Freisa"')],
    'somm/it-lamezia': [('colour code', '"Greco B."', '"Greco"'), ('colour code', '"Greco N. e Marsigliana', '"Greco Nero and Marsigliana'), ('colour code', '"Greco B. e Mantonico', '"Greco and Mantonico'), ('colour code', '"Greco B., Mantonico e Gaglioppo', '"Greco, Mantonico and Gaglioppo')],
    'somm/it-aglianico-del-vulture': [('colour codes', 'Aglianico del Vulture N. e/o Aglianico N.', 'Aglianico del Vulture and/or Aglianico')],
    'somm/it-aglianico-del-vulture-superiore': [('colour codes', 'Aglianico del Vulture N. e/o Aglianico N.', 'Aglianico del Vulture and/or Aglianico')],
    'wines/it-fortana-del-taro': [('colour code', 'Fortana N. is', 'Fortana is')], 'wines/it-freisa-d-asti': [('colour code', 'Freisa N. is', 'Freisa is')],
    'wines/it-villamagna': [('colour code', 'Montepulciano N. is', 'Montepulciano is')],
    'web/grape_images/s': [('file letter', 'FR 392-83)a","via"', 'FR 392-83)","via"')],
    'somm/it-erice': [('colour code', '"Sauvignon B."', '"Sauvignon"')], 'somm/it-benaco-bresciano': [('colour code', '"Rebo N."', '"Rebo"')],
    'somm/it-greco-di-tufo': [('colour code', '"Greco B."', '"Greco"'), ('colour code', '"Coda di Volpe B."', '"Coda di Volpe"')],
    'regions/us-diablo-grande': [('a sentence stood as a name', '["refered by many newspaper articles as the  \\"Oak Flats Valley Ranch\\" or the \\"Oak Flats Valley\\""]', '["Oak Flats Valley Ranch", "Oak Flats Valley"]')],
    'web/regions': [('a sentence stood as a name', '["refered by many newspaper articles as the  \\"Oak Flats Valley Ranch\\" or the \\"Oak Flats Valley\\""]', '["Oak Flats Valley Ranch","Oak Flats Valley"]')],
    'web/search': [('a sentence stood as a name', '"refered by many newspaper articles as the oak flats valley ranch or the oak flats valley"', '"oak flats valley ranch","oak flats valley"')],
    'somm/it-bianco-capena': [('cut quotation', "The palate line is cut: only '...4,01 a 20,00 g/l) caratteristico e gradevole' survives, suggesting a sugar range for a sweeter style.",
                               "The palate line is cut: only its end survives, with a sugar range up to 20 g/l, which suggests a sweeter style.")],
    'somm/it-venezia': [('cut in half', 'Cabernet ( da Cabernet franc e/o Cabernet Sauvignon e/o Carmenère)', 'Cabernet (Cabernet Franc, Cabernet Sauvignon and/or Carmenère)')],
    'wines/nz-marlborough': [('address inside a name', 'Olivier Lemoine (https://Photo-Terroir.fr)', 'Olivier Lemoine, Photo-Terroir.fr')],
    'wines/es-rias-baixas': [('address inside a name', 'gl:User:Iago Pillado', 'Iago Pillado')],
    'web/grape_images/e': [AGR], 'web/grape_images': [AGR, UNK, CONC, ('file letter', 'FR 392-83)a","via"', 'FR 392-83)","via"')], 'web/grape_images/d': [UNK], 'web/grape_images/g': [UNK], 'web/grape_images/c': [CONC]}

for p in sorted(REG.glob('*.json')):
    raw, d = load(p)
    if not isinstance(d, dict):
        continue
    rid, g = p.stem, d.get('grapes')
    if g:
        names(g)
        if rid in ROLES:
            g['roles'] = roles(rid, g)
        if rid == 'fr-rasteau':   # no shares to rebuild from: repeats and a name cut in the table are closed up
            for r in g['roles']:
                for k in ('principal', 'complementary', 'accessory'):
                    keep = {}
                    for x in r.get(k) or []:
                        if x['name'].startswith('Brun'):
                            x = {'name': 'Brun argenté', 'id': 'brun-argente'}
                        keep.setdefault(x['name'].lower(), x)
                    if k in r:
                        r[k] = list(keep.values())
        if rid in FIRST:
            pr = g['principal']
            if rid == 'it-greco-di-tufo' and 'greco' not in pr:
                pr.append('greco')
                g['principal_unresolved'] = [x for x in g.get('principal_unresolved') or [] if x != 'Greco Bianco']
            for i in FIRST[rid]:
                assert i in pr, (rid, i, pr)
            g['principal'] = FIRST[rid] + [x for x in pr if x not in FIRST[rid]]
        if rid in LEAD:
            g['lead'] = LEAD[rid]
    for key, a, z in ONE.get(f'regions/{rid}', []):
        x = json.dumps(d, ensure_ascii=False)
        if a in x:
            done['single fixes'] += 1
            d = json.loads(x.replace(a, z))
            g = d.get('grapes')
    b = (d.get('official_texts') or {}).get('boundary')
    if b and rid.startswith('us-'):
        t = b['text'].replace('&#39;', "'").replace('&amp;', '&')
        if len(re.findall(r'[^\n.;:]\n(?=[^\n])', t)) > 8:      # a text broken at every line's end
            t = re.sub(r'(?<=[^\n])\n(?=[^\n])(?!\(\d+\)|\([a-z]\)|\(i)', ' ', t)
        done['boundary texts'] += t != b['text']
        b['text'] = t
    m = re.fullmatch(r'(.*?) ?(\d+) names? in that list could not be matched to a variety in the atlas: (.+)\.', (g or {}).get('note') or '')
    if m:       # the same list again, as a sentence
        was = [x for x in m[3].split(', ') if not re.fullmatch(r'(spumanti di )?qualità\)', x, re.I)]
        now = list(dict.fromkeys(clean(x) for x in was))
        n = len(now) if len(now) != len(m[3].split(', ')) else int(m[2])
        g['note'] = m[1] + (f' {n} name{"s" if n > 1 else ""} in that list could not be matched to a variety in the atlas: {", ".join(now)}.' if now else '')
    for it in (d.get('gaps') or {}).get('items') or []:
        if it['what'] == 'Grape names not linked to a variety':
            it['names'] = list(dict.fromkeys(clean(x) for x in it['names'] if not re.fullmatch(r'(spumanti di )?qualità\)', x)))
    if d.get('gaps'):
        d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Grape names not linked to a variety' or i['names']]
    save(p, raw, d)

for f, fixes in ONE.items():
    if f.startswith('regions/'):
        continue
    p = ROOT / 'data' / f'{f}.json'
    raw = new = p.read_text(encoding='utf-8')
    for _, a, z in fixes:
        done['single fixes'] += new.count(a)
        new = new.replace(a, z)
    if new != raw:
        json.loads(new)
        p.write_text(new, encoding='utf-8')
        done['files'] += 1

for a, b in done.items():
    print(a, b)
