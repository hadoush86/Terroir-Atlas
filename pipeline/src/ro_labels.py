"""English for the plain Romanian colour labels ("vinuri albe", "Vin roşu") in data/wines/ro-*.json, and the stray n
that the scholarly table adds to Fetească Neagră in the grape names of data/regions/ro-*.json, plus its misspelling
Băbeasacă for Băbească (the official Romanian specifications print Băbească). Safe to run again."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COLOUR = [(r'alb[e]?', 'White'), (r'ro[sz][eé]', 'Rosé'), (r'ro[sşș](u|ii)', 'Red')]


def english(name):
    m = re.fullmatch(r'(vin|vinuri) (\S+)( \(.+\))?', name, re.I)
    for pat, en in COLOUR if m else ():
        if re.fullmatch(pat, m[2], re.I):
            return en + (' wine' if m[1].lower() == 'vin' else ' wines')


labels, grapes = [], []
for p in sorted((ROOT / 'data/wines').glob('ro-*.json')):
    raw = p.read_text(); d = json.loads(raw); hit = False
    for w in (d.get('styles') or {}).get('list') or []:
        en = english(w['name'])
        if en and not w.get('name_en'):
            w['name_en'] = en; hit = True
    if hit:
        labels.append(p.stem)
        one = '\n' not in raw.strip()
        p.write_text(json.dumps(d, ensure_ascii=False, **({'separators': (',', ':')} if one else {'indent': 1})) + ('\n' if raw.endswith('\n') else ''))
for p in sorted((ROOT / 'data/regions').glob('ro-*.json')):
    raw = p.read_text()
    if 'Neagrăn' in raw:
        p.write_text(re.sub(r'Neagrăn\b', 'Neagră', raw)); grapes.append(p.stem)
spelling = []
for p in sorted((ROOT / 'data/regions').glob('ro-*.json')):
    raw = p.read_text()
    if 'Băbeasacă' in raw:
        p.write_text(raw.replace('Băbeasacă', 'Băbească')); spelling.append(p.stem)
print('Băbească spelling:', len(spelling), *spelling)
print('labels:', len(labels), *labels, '\nstray n:', len(grapes), *grapes)
