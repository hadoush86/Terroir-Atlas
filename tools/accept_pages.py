"""Accept changed page files by name, after looking at what changed (see tests/page_lock.py).

python3 tools/accept_pages.py                         list what is not accepted yet
python3 tools/accept_pages.py it-gattinara fr-morgon  show old and new text for these pages in every group, then accept
python3 tools/accept_pages.py data/web/wines          one file only
There is no "all": a long list of pages nobody meant to change is what the lock is for.
"""
import json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tests'))
import page_lock as L


def rows(a, b, at=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in {**a, **b}: yield from rows(a.get(k), b.get(k), f'{at}.{k}')
    elif a != b: yield f'{at[1:]}: {json.dumps(a, ensure_ascii=False)[:160]}  ->  {json.dumps(b, ensure_ascii=False)[:160]}'


def main(names):
    ch = dict(L.changes())
    if not names:
        print(*[f'{f} {w}' for f, w in ch.items()] or ['nothing to accept'], sep='\n'); return
    lock = json.loads(L.LOCK.read_text()); now = L.fingerprints()
    unknown = [n for n in names if not any(n in (f, f.rsplit('/', 1)[1]) for f in ch)]
    if unknown: sys.exit(f'not changed, or no such page: {unknown}. Nothing was accepted.')
    for f, what in ch.items():
        g, k = f.rsplit('/', 1)
        if f not in names and k not in names: continue
        old = subprocess.run(['git', 'show', f'HEAD:{f}.json'], cwd=ROOT, capture_output=True, text=True).stdout
        new = ROOT / f'{f}.json'
        print(f, what)
        if what == 'changed' and old:
            for i, r in enumerate(rows(json.loads(old), json.loads(new.read_text('utf8')))):
                if i == 12: print('    ...'); break
                print('   ', r)
        if what == 'deleted': lock[g].pop(k)
        else: lock.setdefault(g, {})[k] = now[g][k]
    L.LOCK.write_text(json.dumps({g: dict(sorted(v.items())) for g, v in lock.items()}, indent=0, separators=(',', ':')) + '\n')


if __name__ == '__main__': main(sys.argv[1:])
