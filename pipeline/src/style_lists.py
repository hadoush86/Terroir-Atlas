"""Adds to the style lists (data/web/styles.json) every area whose own page has since named the style. Safe to repeat.

build_styles.py wrote the lists once; pages corrected later (new rule books, more official pages) named wines the lists did not know,
so an area could show a white wine on its page and be missing from White. This step reads the pages again with the same rules.
It only adds. An area already listed stays, because some were added by hand from a text the page files do not hold.
The one exception: American areas whose pages state origin only are taken off the planting-statistics lists (owner decision, 30 December 2026).
"""
import json, pathlib
import build_styles
import us_origin

P = pathlib.Path(__file__).resolve().parents[2] / 'data/web/styles.json'


def main():
    raw = P.read_text('utf8')
    now, new = json.loads(raw), {e['key']: e for e in build_styles.compute()['styles']}
    for e in now['styles']:
        added = sorted(set(new[e['key']]['ids']) - set(e['ids']))
        e['ids'] = sorted({*e['ids'], *added})
        for k in ('semi', 'typical'):
            if k in e:
                e[k] = sorted({*e[k], *new[e['key']].get(k, [])} - set(e['ids']) - (set(us_origin.IDS) if k == 'typical' else set()))
        if 'typical' in e:
            e['typical_what'] = new[e['key']]['typical_what']
        if added:
            print(e['key'], len(added), 'added:', ' '.join(added))
    out = json.dumps(now, ensure_ascii=False, separators=(',', ':'))
    if out != raw:
        P.write_text(out, 'utf8')
    print({e['key']: sum(len(e.get(k, [])) for k in ('ids', 'semi', 'typical')) for e in now['styles']})


if __name__ == '__main__':
    main()
