"""Writes the full list of official wine colours to data/somm where the tasting notes describe only some of them.

The Colour line on a page comes from the wines the rule book describes. Bandol's describes only its whites,
so the page said White alone. pipeline/config/official_colours.json lists such areas with the official words.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    bad = []
    for rid, x in json.loads((ROOT / 'pipeline/config/official_colours.json').read_text()).items():
        if rid.startswith('_'):
            continue
        t = json.loads((ROOT / f'data/regions/{rid}.json').read_text())['official_texts']['wine']['original']
        if x['src'] not in re.sub(r'\s+', ' ', t):
            bad.append(rid)
            continue
        p = ROOT / f'data/somm/{rid}.json'
        d = json.loads(p.read_text())
        d['colours'], d['colours_src'] = x['colours'], x['src']
        p.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
    if bad:
        sys.exit('words not in the official text: ' + ', '.join(bad))


if __name__ == '__main__':
    main()
