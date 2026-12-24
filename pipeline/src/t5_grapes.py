"""Tier 5, fourth nine (24 Dec 2026): the vine catalogue, Wines of Portugal and the IVV all write Touriga Franca, so the pages do too.
The older name, Touriga Francesa, stays a second name and still finds the page. Safe to repeat.

Run: python3 pipeline/src/t5_grapes.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
RENAME = [('touriga-franca', 'Touriga Francesa', 'Touriga Franca')]
FILES = ['data/grapes/{}.json', 'data/grapes/index.json', 'data/web/grapes.json', 'data/web/search.json', 'data/web/families.json', 'data/web/country_grapes.json']


def rename(node, gid, old, new, own=False):
    """Change the shown name wherever a record carries this grape's id."""
    if isinstance(node, list):
        return [rename(x, gid, old, new, own) for x in node]
    if not isinstance(node, dict):
        return node
    here = own or node.get('id') == gid
    out = {}
    for k, v in node.items():
        if here and k in ('name', 'display_name', 't') and v == old: out[k] = new
        elif k == gid and isinstance(v, list) and v and v[0] == old: out[k] = [new, *v[1:]]
        else: out[k] = rename(v, gid, old, new)
    return out


if __name__ == '__main__':
    n = 0
    for gid, old, new in RENAME:
        for f in FILES:
            p = ROOT / f.format(gid); raw = p.read_text('utf8'); d = json.loads(raw); e = rename(d, gid, old, new)
            if e == d: continue
            # keep each file's own layout: swap the quoted name only where the record changed
            shapes = [dict(separators=(',', ':')), {}, dict(indent=1), dict(indent=0), dict(indent=2)]
            shape = next(s for s in shapes if json.dumps(d, ensure_ascii=False, **s) == raw.rstrip('\n'))
            p.write_text(json.dumps(e, ensure_ascii=False, **shape) + raw[len(raw.rstrip('\n')):], 'utf8'); n += 1
    print(f'{len(RENAME)} grape name, {n} files changed')
