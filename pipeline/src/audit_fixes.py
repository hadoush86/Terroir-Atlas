"""Corrections from the December 2026 data audit, applied to data/regions and data/grapes.

Idempotent: safe to run on already-corrected data. Driven by pipeline/config/audit_fixes.json.
  1. drops text fragments the spec extraction read as grape names (headings, analysis lines)
  2. links names from the specifications to grapes we already have (VIVC synonyms, spellings,
     transliterations), moving them from `unresolved` to `permitted`
  3. splits spec names that hold several varieties, and fixes one wrong link (Czech Frühroter Veltliner)
  4. uses each grape's home-appellation name as its display name where a foreign synonym was shown
  5. lists every region under its parent's `children` when the child names that parent
  6. drops a maximum-yield figure that cannot be right next to the other (hl/ha against kg/ha)
  7. rebuilds the grape -> region back-links and the grape index counts
Run: python3 pipeline/src/audit_fixes.py
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json, os, re, sys, unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
CFG = json.load(open(os.path.join(ROOT, 'pipeline/config/audit_fixes.json')))
sys.path.insert(0, os.path.dirname(__file__))
from build_wines import norm  # same normalisation as the wines build (colour codes, accents, Greek)

RD, GD = os.path.join(ROOT, 'data/regions'), os.path.join(ROOT, 'data/grapes')
JUNK = CFG['junk']
JW, IW, EXACT = set(JUNK['greek_words']), set(JUNK['italian_words']), set(JUNK['exact'])


def is_junk(n):
    s = n.strip()
    if not s or len(s) < 3:
        return True
    if '?' in s:  # an extraction note about a real name, keep it
        return False
    if re.search(r'[0-9%:*–]|\bbar\b|\bvol\b|Vol\b', s):
        return True
    w = [x.lower().strip('.,;()') for x in re.split(r'\s+', s)]
    if any(x in JW for x in w) or len(w) > 5:
        return True
    if any(x in IW for x in w) and not re.match(r'^(Moscato|Malvasia|Uva|Vino )', s):
        return True
    if s.lower() in EXACT or any(s.startswith(p) for p in JUNK['prefixes']):
        return True
    return s.startswith('(') or s.endswith('(')


def uname(u):
    return u if isinstance(u, str) else u.get('name', '')


def load(d, f):
    return json.load(open(os.path.join(d, f)))


def save(d, f, obj, nl=False):
    with open(os.path.join(d, f), 'w') as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)
        if nl:
            fh.write('\n')


def main():
    aliases = {norm(k): v for k, v in CFG['aliases'].items()}
    scoped = {norm(k): v for k, v in CFG['scoped_aliases'].items()}
    gids = {f[:-5] for f in os.listdir(GD) if f.endswith('.json') and f != 'index.json'}
    splits = {s['spec_name']: s for s in CFG['spec_name_splits']}
    files = sorted(f for f in os.listdir(RD) if f.endswith('.json') and f != 'index.json')
    raw = {f: open(os.path.join(RD, f)).read() for f in files}
    regs = {f[:-5]: json.loads(raw[f]) for f in files}
    st = dict(junk=0, linked=0, split=0, kids=0, yields=0)
    added, removed = set(), set()  # (grape, region) back-links to add or take away

    for rid, r in regs.items():
        g = r.get('grapes')
        if not isinstance(g, dict):
            continue
        perm = list(g.get('permitted') or [])
        sn = dict(g.get('spec_names') or {})
        keep = []
        for u in g.get('unresolved') or []:
            n = uname(u)
            if is_junk(n):
                st['junk'] += 1
                continue
            k = norm(n)
            gid = aliases.get(k)
            if not gid and k in scoped and any(rid.startswith(p) for p in scoped[k]['region_prefixes']):
                gid = scoped[k]['grape']
            if gid in gids:
                if gid not in perm:
                    perm.append(gid)
                    added.add((gid, rid))
                sn.setdefault(gid, n)
                st['linked'] += 1
                continue
            keep.append(u)
        for gid, name in list(sn.items()):
            s = splits.get(name)
            if not s:
                continue
            st['split'] += 1
            if s.get('drop') == gid or gid not in s['into']:
                sn.pop(gid, None)
                if gid in perm and (s.get('drop') == gid):
                    perm.remove(gid)
                    removed.add((gid, rid))
            for nid, nname in s['into'].items():
                if nid in gids:
                    sn[nid] = nname
                    if nid not in perm:
                        perm.append(nid)
                        added.add((nid, rid))
            for un in s.get('unresolved', []):
                if not any(uname(x) == un for x in keep):
                    keep.append({'name': un, 'why': 'not among the grapes in this atlas yet'})
        # a fragment of a name that is now linked in full
        keep = [u for u in keep if not any(uname(u) and v.startswith(uname(u)) and v != uname(u) for v in sn.values())]
        g['permitted'] = perm
        if sn:
            g['spec_names'] = sn
        g['unresolved'] = keep

        ya = CFG['yield_anomalies'].get(rid)
        ru = (r.get('styles') or {}).get('rules') or {}
        if ya and ru.get(ya['drop']) == ya['was']:
            ru.pop(ya['drop'])
            st['yields'] += 1
            for s in (r.get('styles') or {}).get('sources') or []:
                if 'Candiago' in (s.get('title') or '') and 'hl/ha and kg/ha' not in (s.get('note') or ''):
                    unit = 'hl/ha' if ya['drop'] == 'max_yield_hl_ha' else 'kg/ha'
                    s['note'] = (s.get('note') or '') + f'. The dataset\'s {unit} figure ({ya["was"]:g}) is left out because its hl/ha and kg/ha cannot both be right'

    for rid, r in regs.items():
        p = r.get('parent')
        if p in regs:
            kids = regs[p].setdefault('children', [])
            if rid not in kids:
                kids.append(rid)
                kids.sort()
                st['kids'] += 1

    for f, r in zip(files, regs.values()):
        if json.loads(raw[f]) != r:  # write only what changed, keeping each file's own ending
            save(RD, f, r, nl=raw[f].endswith('\n'))

    names = CFG['display_names']
    idx = load(GD, 'index.json')
    for e in idx:
        gid = e['id']
        d = load(GD, f'{gid}.json')
        before = json.dumps(d, sort_keys=True)
        regs_of = (set(d.get('regions') or []) | {r for g, r in added if g == gid}) - {r for g, r in removed if g == gid}
        if sorted(regs_of) != (d.get('regions') or []):
            d['regions'] = sorted(regs_of)
        if gid in names:
            d['display_name'] = names[gid]  # why: display_names_why in the config
            e['name'] = names[gid]
        e['n_regions'] = len(d.get('regions') or [])
        if json.dumps(d, sort_keys=True) != before:
            save(GD, f'{gid}.json', d)  # grape files carry no final newline
    json.dump(idx, open(os.path.join(GD, 'index.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print('audit fixes:', st)


if __name__ == '__main__':
    main()
