"""Adds plain English place names (pipeline/config/english_search_names.json) to the search index, for pages whose own
name is in the local language ("Struma Valley" -> Dolinata na Struma). Safe to run again: a name is added once."""
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return ' '.join(re.sub(r'[^a-z0-9]+', ' ', s).split())


names = json.loads((ROOT / 'pipeline/config/english_search_names.json').read_text())
p = ROOT / 'data/web/search.json'
items = json.loads(p.read_text())
regions = {x['id']: x for x in items if x['k'] == 'region'}
missing = [i for i in names if i not in regions]
assert not missing, missing
added = 0
for i, ns in names.items():
    for n in map(norm, ns):
        if n not in regions[i]['n']:
            regions[i]['n'].append(n)
            added += 1
p.write_text(json.dumps(items, ensure_ascii=False, separators=(',', ':')))
print('english search names added:', added)
