"""Fix Programme 2 — Group A (ta-v10-445): A2 non-GI year_created cleanup.

Clears classification.year_created on unregulated/non-GI pages where a winery-founding
or trademark year was being rendered as an appellation creation year in Beginner At a Glance
and the entry seal. Founding/trademark years remain in history/story text.

Targets (confirmed via full-repo sweep of all 3,782 region records):
  - ps-cremisan (1885 winery founding)
  - ps-taybeh (2013 winery founding)
  - sy-jebel-ansariyeh (2003 winery founding)
  - nz-gimblett-gravels (2001 growers' association trademark)

Idempotent and safe for tests/rebuild_gate.py.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGIONS_DIR = ROOT / 'data/regions'

CLEAR_YEAR_CREATED = (
    'ps-cremisan',
    'ps-taybeh',
    'sy-jebel-ansariyeh',
    'nz-gimblett-gravels',
)


def detect_indent_and_nl(p: pathlib.Path):
    raw = p.read_text('utf8')
    has_nl = raw.endswith('\n')
    for line in raw.splitlines()[1:15]:
        if line.startswith(' '):
            n = len(line) - len(line.lstrip(' '))
            if n in (1, 2, 4):
                return n, has_nl
    return None, has_nl


def dump_preserving(p: pathlib.Path, obj):
    ind, has_nl = detect_indent_and_nl(p)
    if ind is None:
        text = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    else:
        text = json.dumps(obj, ensure_ascii=False, indent=ind)
    if has_nl:
        text += '\n'
    if p.read_text('utf8') != text:
        p.write_text(text, 'utf8')
        return True
    return False


def main():
    cleared = 0
    for rid in CLEAR_YEAR_CREATED:
        p = REGIONS_DIR / f'{rid}.json'
        d = json.loads(p.read_text('utf8'))
        cl = d.get('classification') or {}
        if 'year_created' in cl and cl['year_created'] is not None:
            del cl['year_created']
            d['classification'] = cl
            if dump_preserving(p, d):
                cleared += 1
    print(f'p2_group_a: cleared classification.year_created on {cleared} non-GI region files (targets={len(CLEAR_YEAR_CREATED)})')


if __name__ == '__main__':
    main()
