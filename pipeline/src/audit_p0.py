"""Merged audit P0 (26 Dec 2026): grape search whitelist and removal of misleading VIVC homonym synonyms.

- Whitelist 'Pinot Grigio' and 'Grauburgunder' as primary second names ('a') of pinot-gris.
- Remove 'pinot grigio' from pinot-noir and pinot-blanc search synonyms (VIVC lists colour mutations together).
- Remove 'shiraz' from durif search synonyms (Durif is Petite Sirah; Shiraz is Syrah).

Run after t5_east2.py (and english_search_names.py). Safe to run again.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

WHITELIST = {
    'pinot-gris': ['Pinot Grigio', 'Grauburgunder'],
}
DROP_SYN = {
    'pinot-noir': {'pinot grigio'},
    'pinot-blanc': {'pinot grigio'},
    'durif': {'shiraz'},
}


def main():
    sp = ROOT / 'data/web/search.json'
    items = json.loads(sp.read_text('utf8'))
    by = {(e['k'], e['id']): e for e in items}
    for gid, names in WHITELIST.items():
        e = by['grape', gid]
        cur = list(e.get('a') or [])
        for n in names:
            if n not in cur:
                cur.append(n)
        e['a'] = cur
    for gid, bad in DROP_SYN.items():
        e = by['grape', gid]
        e['n'] = [n for n in e['n'] if n not in bad]
        gp = ROOT / f'data/grapes/{gid}.json'
        g = json.loads(gp.read_text('utf8'))
        changed = False
        for syn in g.get('synonyms') or []:
            if syn.get('name', '').strip().lower() in bad and syn.get('search') is not False:
                syn['search'] = False
                changed = True
        if changed:
            gp.write_text(json.dumps(g, ensure_ascii=False, indent=1), 'utf8')
    sp.write_text(json.dumps(items, ensure_ascii=False, separators=(',', ':')), 'utf8')
    print('audit_p0: updated search whitelist and grape synonym exclusions')


if __name__ == '__main__':
    main()
