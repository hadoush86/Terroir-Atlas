"""Page lock: no published page file changes unless the change was accepted by name.

pipeline/page_lock.json holds a short fingerprint of every page file as accepted. Any step, old or new, that touches a
page nobody named shows up here, whatever wrote it; a rebuild that brings older text back fails with the list of pages.
After an intended change: python3 tools/accept_pages.py <page id> [...]   it shows the old and new text first.

Run: python3 tests/page_lock.py
"""
import hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LOCK = ROOT / 'pipeline/page_lock.json'
GROUPS = ('data/curated', 'data/wines', 'data/regions', 'data/somm', 'data/typical', 'data/grapes', 'data/web')
NOT_PAGES = {'data/web/tile_sites'}  # written by the deploy itself


def fingerprints():
    return {g: {p.stem: hashlib.sha256(p.read_bytes()).hexdigest()[:12] for p in sorted((ROOT / g).glob('*.json')) if f'{g}/{p.stem}' not in NOT_PAGES}
            for g in GROUPS}


def changes():
    """[(file without .json, 'changed' | 'added' | 'deleted')] against the accepted state"""
    lock, now = json.loads(LOCK.read_text()), fingerprints(); out = []
    for g in GROUPS:
        a, b = lock.get(g, {}), now[g]
        out += [(f'{g}/{k}', 'deleted' if k not in b else 'added' if k not in a else 'changed') for k in sorted({**a, **b}) if a.get(k) != b.get(k)]
    return out


if __name__ == '__main__':
    ch = changes()
    if ch:
        print(f'page lock FAILED: {len(ch)} page files differ from the accepted ones; look at each, then tools/accept_pages.py:')
        print(*[f'    {f} {what}' for f, what in ch[:20]], *(['    ...'] if len(ch) > 20 else []), sep='\n'); sys.exit(1)
    print(f'page lock: {sum(map(len, fingerprints().values()))} page files as accepted')
