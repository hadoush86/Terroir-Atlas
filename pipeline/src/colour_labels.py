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
    'de': {'weißwein': 'White wine', 'rotwein': 'Red wine', 'roséwein': 'Rosé wine', 'weißweine': 'White wines',
           'rotweine': 'Red wines', 'roséweine': 'Rosé wines', 'roséweine (rosé)': 'Rosé wines'},
    'es': {'vino blanco': 'White wine', 'vino tinto': 'Red wine', 'vino rosado': 'Rosé wine',
           'vinos blancos': 'White wines', 'vinos tintos': 'Red wines', 'vinos rosados': 'Rosé wines',
           'blanco': 'White wine', 'tinto': 'Red wine', 'rosado': 'Rosé wine',
           'blancos': 'White wines', 'tintos': 'Red wines', 'rosados': 'Rosé wines',
           'vino - vinos blancos': 'White wines', 'vino - vinos tintos': 'Red wines',
           'vino - vinos blancos y rosados': 'White and rosé wines',
           'vinos blancos secos': 'Dry white wines', 'blancos dulces': 'Sweet white wines',
           'vino blanco y rosado, seco': 'Dry white and rosé wine', 'vino blanco y rosado, dulce': 'Sweet white and rosé wine',
           'vino de aguja': 'Semi-sparkling wine', 'vinos de aguja': 'Semi-sparkling wines',
           'vino blanco, rosado y tinto de aguja': 'White, rosé and red semi-sparkling wine',
           'vino espumoso': 'Sparkling wine', 'vino espumoso blanco': 'White sparkling wine',
           'vino espumoso rosado': 'Rosé sparkling wine'},
    'pt': {'vinho branco': 'White wine', 'vinho tinto': 'Red wine', 'vinho rosado': 'Rosé wine', 'vinho rosé': 'Rosé wine',
           'vinho rosado ou rosé': 'Rosé wine', 'vinho espumante': 'Sparkling wine', 'vinho frisante': 'Semi-sparkling wine'},
    'hu': {'vörösborok': 'Red wines'},
    'at': {'weißwein': 'White wine', 'rotwein': 'Red wine'},
    'si': {'belo vino': 'White wine', 'rdeče vino': 'Red wine', 'rose vino': 'Rosé wine', 'rose vina': 'Rosé wines',
           'peneče vino (penina)': 'Sparkling wine'},
    'bg': {'бели вина': 'White wines', 'червени вина': 'Red wines', 'розе': 'Rosé wine'},
}
EN['it'] = {'rosso': 'Red wine', 'rosato': 'Rosé wine', 'bianco / bianco vergine': 'White / White Vergine',
            'bianco frizzante': 'White semi-sparkling wine', 'rosso frizzante': 'Red semi-sparkling wine',
            'rosato frizzante': 'Rosé semi-sparkling wine'}
EN['fr'] = {'vin rouge': 'Red wine', 'vin rosé': 'Rosé wine', 'vin blanc': 'White wine',
            'vin tranquille rouge': 'Still red wine', 'vin tranquille rosé': 'Still rosé wine',
            'vin tranquille blanc': 'Still white wine'}
EN['de'].update({'rosé': 'Rosé wine', 'weissherbst': 'Rosé, a traditional name'})
for hu, en in {'fehér': 'White', 'vörös': 'Red', 'rozé': 'Rosé', 'rosé': 'Rosé'}.items():
    for a in (hu, f'{hu}bor', f'{hu} bor', f'bor - {hu}'):
        EN['hu'][a] = f'{en} wine'
    for a in (f'{hu} pezsgő', f'pezsgő - {hu}'):
        EN['hu'][a] = f'{en} sparkling wine'
    EN['hu'][f'gyöngyözőbor - {hu}'] = f'{en} semi-sparkling wine'
GR = {'λευκός': 'white', 'ερυθρός': 'red', 'ερυθρωπός': 'rosé', 'ξηρός': 'dry', 'ημίξηρος': 'semi-dry',
      'ημίγλυκος': 'semi-sweet', 'γλυκός': 'sweet', 'αφρώδης': 'sparkling', 'ημιαφρώδης': 'semi-sparkling'}


def greek(name):
    """A label made only of the word for wine plus colour, sweetness and sparkle words, in any order; else None."""
    ws = name.split()
    if 'οίνος' not in ws or len(ws) < 2 or any(w != 'οίνος' and w not in GR for w in ws):
        return None
    en = [GR[w] for w in ws if w != 'οίνος']
    order = ['dry', 'semi-dry', 'semi-sweet', 'sweet', 'white', 'red', 'rosé', 'semi-sparkling', 'sparkling']
    return ' '.join(sorted(en, key=order.index)).capitalize() + ' wine'


done = {}
for p in sorted((ROOT / 'data/wines').glob('*.json')):
    cc = p.stem[:2]; m = EN.get(cc, {})
    if cc not in EN and cc != 'gr':
        continue
    raw = p.read_text(); d = json.loads(raw); n = 0
    for w in (d.get('styles') or {}).get('list') or []:
        key = w['name'].strip().lower(); en = m.get(key) or (greek(key) if cc == 'gr' else None)
        if en and not w.get('name_en'):
            w['name_en'] = en; n += 1
    if n:
        one = '\n' not in raw.strip()
        p.write_text(json.dumps(d, ensure_ascii=False, **({'separators': (',', ':')} if one else {'indent': 1})) + ('\n' if raw.endswith('\n') else ''))
        done.setdefault(p.stem[:2], []).append(p.stem)
print('English labels added, pages:', {k: len(v) for k, v in done.items()})
