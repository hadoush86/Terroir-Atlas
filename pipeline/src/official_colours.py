"""Writes the full list of official wine colours to data/somm where the tasting notes describe only some of them.

The Colour line on a page comes from the wines the rule book describes. Bandol's describes only its whites,
so the page said White alone. pipeline/config/official_colours.json lists such areas with the official words.
An area with no tasting notes at all (most French IGPs) gets the colours and kinds of wine on its own record.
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
        if not p.exists():
            q = ROOT / f'data/regions/{rid}.json'
            d = json.loads(q.read_text())
            o = d['official_texts']['wine']['sources'][0]
            d['styles'] = {**(d.get('styles') or {}), 'colours': x['colours'], 'eu_categories': x['styles'],
                           'colours_words': x['src'],
                           'colours_source': {k: o[k] for k in ('url', 'title', 'publisher', 'accessed', 'tier') if k in o}}
            q.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
            continue
        d = json.loads(p.read_text())
        d['colours'], d['colours_src'] = x['colours'], x['src']
        if 'kind' in x:  # a fortified wine gets no serving line for still wine
            d['colours_kind'] = x['kind']
        p.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
    if bad:
        sys.exit('words not in the official text: ' + ', '.join(bad))


if __name__ == '__main__':
    main()
