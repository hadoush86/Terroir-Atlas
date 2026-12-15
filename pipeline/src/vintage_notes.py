#!/usr/bin/env python3
"""Vintage ratings published by official bodies (consejos reguladores, consorzi), as read from each body's own page.
pipeline/content/vintages.json -> data/web/vintages.json. Only regions that exist get an entry; nothing is rated by us."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = json.load(open(os.path.join(ROOT, 'pipeline', 'content', 'vintages.json')))
regs = {k: v for k, v in src['regions'].items() if os.path.exists(os.path.join(ROOT, 'data', 'regions', k + '.json'))
        and v.get('years') and v.get('sources') and v['body'] in src['bodies']}
out = {'_about': src['_about'], 'bodies': src['bodies'], 'regions': regs, 'checked': src.get('checked', [])}
json.dump(out, open(os.path.join(ROOT, 'data', 'web', 'vintages.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('vintage_notes:', len(regs), 'regions,', sum(len(v['years']) for v in regs.values()), 'years')
