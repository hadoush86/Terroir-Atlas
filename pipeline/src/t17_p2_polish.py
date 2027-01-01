"""P2 hierarchy polish: wire us-augusta upward parent pointer to us-ozark-mountain."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    rp = ROOT / 'data/regions/us-augusta.json'
    raw = rp.read_text('utf8')
    d = json.loads(raw)
    if d.get('parent') != 'us-ozark-mountain':
        d['parent'] = 'us-ozark-mountain'
        rp.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''), 'utf8')

    wp = ROOT / 'data/web/regions.json'
    wraw = wp.read_text('utf8')
    wj = json.loads(wraw)
    changed = False
    for e in wj:
        if e.get('id') == 'us-augusta' and e.get('parent') != 'us-ozark-mountain':
            e['parent'] = 'us-ozark-mountain'
            changed = True
    if changed:
        wp.write_text(json.dumps(wj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    main()
