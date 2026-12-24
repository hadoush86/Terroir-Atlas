#!/usr/bin/env python3
"""Sommelier layer from the official specifications.

Reads pipeline/content/spec_layer/*.json: per region, what the official text
itself says (tasting description per wine, food it names, grape shares, and the
ladder of minimum alcohol / must weight / ageing per quality term). These files
were read from the Italian disciplinari (MASAF), the French cahiers des charges
and the EU single documents and product specifications (eAmbrosia); every entry
carries `src`, the words of the official text it rests on.

Writes data/somm/<id>.json per region and data/web/somm.json (index of which
regions have which parts). Region files are left untouched.
Nothing here is written by us: where the text has no description, the region
has no tasting entry.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json, glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'pipeline', 'content', 'spec_layer')
OUT = os.path.join(ROOT, 'data', 'somm')
REG = os.path.join(ROOT, 'data', 'regions')
WEB = os.path.join(ROOT, 'data', 'web', 'somm.json')

# Regions whose text was the wrong document (shared or neighbouring
# specification); left empty rather than shown under the wrong name.
WRONG_DOC = {
    'it-romagna': 'the text found is the Emilia-Romagna disciplinare',
    'it-prosecco': 'the text found is the Conegliano Valdobbiadene DOCG disciplinare',
    'fr-saint-emilion': 'the text found is the Saint-Emilion grand cru cahier',
}

MASAF = {'url': 'https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/4625',
         'publisher': "Ministero dell'agricoltura, della sovranità alimentare e delle foreste (MASAF)"}
EAMB = {'url': 'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
        'publisher': 'European Commission, eAmbrosia (EU geographical indications register)'}

# Values the reading inferred rather than found in the text (its own notes say so): dropped, so only stated rules show.
INFERRED = {
    'it-brunello-di-montalcino': [('Riserva', ('min_natural_alcohol', 'min_total_alcohol'))],
    'it-casteggio': [('Riserva', ('wood_months', 'bottle_months'))],
    'it-san-severo': [('Uva di Troia Riserva', ('release',))],
    'it-colli-martani': [('Riserva', ('counted_from',))],
    'it-lago-di-caldaro': [('classico superiore', ('min_natural_alcohol',))],
}
SHARE_BASIS_INFERRED = {'pt-bucelas'}

COLOURS = {'white', 'red', 'rose'}
KINDS = {'still', 'sparkling', 'semi-sparkling', 'dried-grape', 'fortified', 'sweet', 'late-harvest'}
ROLES = {'principal', 'complementary', 'accessory'}
UNITS = {'g/l sugar': 'g/l sugar', 'Oechsle': '°Oechsle', 'KMW': '°KMW', 'Baume': '°Baumé'}


def s(v, n=300):
    if not isinstance(v, str):
        return None
    v = re.sub(r'\s+', ' ', v).strip()
    return (v[:n - 1] + '…') if len(v) > n else (v or None)


def num(v, lo, hi):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return v if lo <= v <= hi else None


def clean_wine(w):
    out = {'name': s(w.get('name'), 120), 'name_en': s(w.get('name_en'), 120),
           'colour': w.get('colour') if w.get('colour') in COLOURS else None,
           'kind': w.get('kind') if w.get('kind') in KINDS else None,
           'appearance': s(w.get('appearance'), 240), 'nose': s(w.get('nose'), 240),
           'palate': s(w.get('palate'), 300), 'src': s(w.get('src'), 400)}
    if not (out['appearance'] or out['nose'] or out['palate']) or not out['src']:
        return None
    return {k: v for k, v in out.items() if v is not None}


def clean_share(x):
    grapes = []
    for g in x.get('grapes') or []:
        name = s(g.get('name'), 80)
        if not name:
            continue
        mn, mx = num(g.get('min'), 0, 100), num(g.get('max'), 0, 100)
        if mn is not None and mx is not None and mn > mx:
            mn = mx = None
        e = {'name': name}
        if mn is not None: e['min'] = mn
        if mx is not None: e['max'] = mx
        if g.get('role') in ROLES: e['role'] = g['role']
        grapes.append(e)
    if not grapes or not s(x.get('src')):
        return None
    out = {'wine': s(x.get('wine'), 120), 'grapes': grapes, 'others': s(x.get('others'), 300),
           'basis': x.get('basis') if x.get('basis') in ('vineyard', 'blend') else None,
           'src': s(x.get('src'), 400)}
    return {k: v for k, v in out.items() if v is not None}


def clean_step(l, country):
    out = {'term': s(l.get('term'), 120)}
    for k, lo, hi in (('min_natural_alcohol', 4, 25), ('min_total_alcohol', 4, 25),
                      ('min_ageing_months', 0, 600), ('wood_months', 0, 600), ('bottle_months', 0, 600)):
        v = num(l.get(k), lo, hi)
        if v is not None:
            out[k] = v
    mw = l.get('min_must_weight')
    if isinstance(mw, dict) and num(mw.get('value'), 1, 1000) is not None and mw.get('unit') in UNITS:
        unit = UNITS[mw['unit']]
        if country == 'hu' and mw['unit'] == 'KMW':
            unit = '°MM (Hungarian must degree)'
        out['min_must_weight'] = {'value': mw['value'], 'unit': unit}
    for k in ('counted_from', 'release'):
        if s(l.get(k)):
            out[k] = s(l.get(k), 160)
    out['src'] = s(l.get('src'), 400)
    if not out['term'] or not out['src'] or len(out) <= 2:
        return None
    return out


def source_for(rid, meta):
    m = meta.get(rid) or {}
    if m.get('kind') == 'disciplinare':
        return dict(MASAF, title='Disciplinare di produzione: ' + m['doc'], register_id=m.get('register_id'),
                    lang='it')
    parts = m.get('parts') or []
    if any(p.startswith('cahier') for p in parts):
        title = 'Cahier des charges (product specification) ' + m.get('doc', '')
    elif any('product specification' in p for p in parts):
        title = 'Single document and product specification ' + m.get('doc', '')
    else:
        title = 'Single document ' + m.get('doc', '')
    return dict(EAMB, title=title.strip(), register_id=m.get('register_id'))


def main():
    meta = json.load(open(os.path.join(SRC, '_sources.json')))
    items = {}
    fills = []
    for f in sorted(glob.glob(os.path.join(SRC, '*.json'))):
        name = os.path.basename(f)
        if name.startswith('_'):
            continue
        data = json.load(open(f))
        if name == 'frfill.json':
            fills = data
            continue
        for it in data:
            items[it['id']] = it
    for fx in fills:  # second reading of French product descriptions
        it = items.get(fx['id'])
        if it is not None and not it.get('wines') and fx.get('wines'):
            it['wines'] = fx['wines']
            it['summary'] = fx.get('summary') or it.get('summary')
            it['pairings'] = fx.get('pairings') or it.get('pairings')

    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, '*.json')):
        os.remove(f)
    index, counts = {}, {'regions': 0, 'tasting': 0, 'shares': 0, 'ladder': 0, 'pairings': 0}
    for rid, it in sorted(items.items()):
        if rid in WRONG_DOC or not os.path.exists(os.path.join(REG, rid + '.json')):
            continue
        country = rid.split('-')[0]
        wines = [w for w in (clean_wine(w) for w in it.get('wines') or []) if w]
        shares = [x for x in (clean_share(x) for x in it.get('shares') or []) if x]
        ladder = [x for x in (clean_step(x, country) for x in it.get('ladder') or []) if x]
        for term, fields in INFERRED.get(rid, []):
            for x in ladder:
                if term in x['term']:
                    for f in fields:
                        x.pop(f, None)
        ladder = [x for x in ladder if len(x) > 2]
        if rid in SHARE_BASIS_INFERRED:
            for x in shares:
                x.pop('basis', None)
        if country == 'hu' and re.search(r'tömeg|mass', it.get('notes') or '', re.I):
            for x in ladder:  # the Hungarian single document states these as per cent by mass (tömegszázalék)
                if 'min_total_alcohol' in x:
                    x['alcohol_by_mass'] = True
        pair = [{'dish': s(p.get('dish'), 120), 'src': s(p.get('src'), 400)}
                for p in it.get('pairings') or [] if s(p.get('dish')) and s(p.get('src'))]
        summary = s(it.get('summary'), 400) if wines else None
        if not (wines or shares or ladder or pair):
            continue
        rec = {'id': rid, 'source': source_for(rid, meta),
               'about': 'Read from the official text named in source; each entry quotes the words it rests on (src). '
                        'Colours, kinds and English renderings were added by reading those words.'}
        if wines: rec['wines'] = wines
        if summary: rec['summary'] = summary
        if pair: rec['pairings'] = pair
        if shares: rec['shares'] = shares
        if ladder: rec['ladder'] = ladder
        notes = it.get('notes') or ''
        if rid in INFERRED or rid in SHARE_BASIS_INFERRED:  # the sentence that told of the dropped inference
            notes = ' '.join(x for x in re.split(r'(?<=\.)\s+', notes) if not re.search(r'assum|infer', x, re.I))
        if s(notes, 600): rec['notes'] = s(notes, 600)
        with open(os.path.join(OUT, rid + '.json'), 'w') as fh:
            json.dump(rec, fh, ensure_ascii=False, separators=(',', ':'))
        flags = ('t' if wines else '') + ('s' if shares else '') + ('l' if ladder else '') + ('p' if pair else '')
        index[rid] = flags
        counts['regions'] += 1
        counts['tasting'] += bool(wines); counts['shares'] += bool(shares)
        counts['ladder'] += bool(ladder); counts['pairings'] += bool(pair)
    with open(WEB, 'w') as fh:
        json.dump({'_about': 'Regions with a sommelier layer read from the official specification: '
                             't tasting, s grape shares, l ageing and must-weight ladder, p food named.',
                   'counts': counts, 'regions': index}, fh, ensure_ascii=False, separators=(',', ':'))
    print('spec_sommelier:', counts)


if __name__ == '__main__':
    main()
