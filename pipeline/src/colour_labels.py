"""English for plain style labels in the local language ("Witte wijn", "Rødvin") in data/wines, by country.
Only an exact, plain colour or sparkling label is touched, and only where no English stands yet. Safe to run again."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EN = {
    'nl': {'witte wijn': 'White wine', 'rode wijn': 'Red wine'},
    'be': {'witte wijn': 'White wine', 'rode wijn': 'Red wine', 'mousserende wijn': 'Sparkling wine',
           'vin blanc': 'White wine', 'vin rouge': 'Red wine', 'vin rosé': 'Rosé wine'},
    'dk': {'rødvin': 'Red wine', 'hvidvin': 'White wine', 'rosévin': 'Rosé wine', 'mousserende vin': 'Sparkling wine'},
    'cz': {'bílá vína': 'White wines', 'červená vína': 'Red wines', 'růžová vína': 'Rosé wines',
           'bílé šumivé víno': 'White sparkling wine', 'červené šumivé víno': 'Red sparkling wine',
           'růžové šumivé víno': 'Rosé sparkling wine', 'bílé perlivé víno': 'White semi-sparkling wine',
           'růžové perlivé víno': 'Rosé semi-sparkling wine', 'červené perlivé víno': 'Red semi-sparkling wine'},
    'cy': {'ερυθρωπός οίνος': 'Rosé wine', 'λευκός οίνος': 'White wine', 'ερυθρός οίνος': 'Red wine',
           'ερυθρός ξηρός οίνος': 'Dry red wine', 'λευκός ξηρός οίνος': 'Dry white wine'},
}
done = {}
for p in sorted((ROOT / 'data/wines').glob('*.json')):
    m = EN.get(p.stem[:2])
    if not m:
        continue
    raw = p.read_text(); d = json.loads(raw); n = 0
    for w in (d.get('styles') or {}).get('list') or []:
        if not w.get('name_en') and w['name'].strip().lower() in m:
            w['name_en'] = m[w['name'].strip().lower()]; n += 1
    if n:
        one = '\n' not in raw.strip()
        p.write_text(json.dumps(d, ensure_ascii=False, **({'separators': (',', ':')} if one else {'indent': 1})) + ('\n' if raw.endswith('\n') else ''))
        done.setdefault(p.stem[:2], []).append(p.stem)
print('English labels added:', {k: len(v) for k, v in done.items()}, done)
