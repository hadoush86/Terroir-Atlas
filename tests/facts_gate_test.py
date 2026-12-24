"""Proof that the facts gate fails when it should: breaks a scratch copy of the pages on purpose, one fault at a time.

Run: python3 tests/facts_gate_test.py
"""
import json, pathlib, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
C, W = 'data/curated/{}.json', 'data/wines/{}.json'


def put(k, v): return lambda o: o.__setitem__(k, v)
def text(k, a, b): return lambda p: p[k].__setitem__('text', p[k]['text'].replace(a, b))
def first(p): return p['producers']['list'][0]


CASES = [  # what is broken, page file, how, words the gate must say
    ('false figure: Monastrell 60 years', C.format('es-yecla'), text('age', '10 or more years', '60 years'), 'says Monastrell 60 years'),
    ('false figure: 5–10 instead of 10 or more', C.format('es-yecla'), text('age', '10 or more', '5–10'), 'says Monastrell 5–10 years'),
    ('false decanting time', C.format('nz-central-otago'), text('decant', '30 minutes', 'an hour'), 'says Pinot Noir 60'),
    ('decanting for a wine that needs none', C.format('es-montsant'), text('decant', 'Garnacha Blanca: no decanting needed.', 'Garnacha Blanca: two hours.'), 'cannot be checked'),
    ('main grape left out', C.format('es-calatayud'), text('age', ', Tempranillo and Macabeo', ''), 'leaves out the main grape Tempranillo'),
    ('grape with a figure called "no figure"', C.format('it-etna'), text('age', 'No figure was found for Carricante', 'No figure was found for Nerello Mascalese'), 'which was not looked up'),
    ('long keeping time in a region’s own sentence', C.format('it-gattinara'), text('age', '30 years', '80 years'), 'not on the reviewed list'),
    ('general guide without its label', C.format('es-yecla'), text('age', 'General guide by grape, not a rule of the region. ', ''), 'not labelled'),
    ('shop as source, tagged honestly', C.format('it-gattinara'), lambda p: p['age']['src'].append({**p['age']['src'][0], 'url': 'https://www.vino.com/x', 'tier': 'secondary'}), 'rests on a shop'),
    ('shop as source, tagged official', C.format('it-gattinara'), lambda p: p['age']['src'].append({**p['age']['src'][0], 'url': 'https://www.vino.com/x'}), 'never reviewed'),
    ('shop as source of a producer', W.format('es-yecla'), lambda p: first(p)['source'].__setitem__('url', 'https://www.vinissimus.com/x'), 'never reviewed'),
    ('missing reading date', C.format('fr-morgon'), lambda p: p['age']['src'][0].pop('accessed'), 'no reading date'),
    ('reading date in the future', C.format('fr-morgon'), lambda p: p['age']['src'][0].__setitem__('accessed', '2062-12-24'), 'cannot be right'),
    ('missing kind of source', C.format('fr-morgon'), lambda p: p['age']['src'][0].pop('tier'), 'kind of source is missing'),
    ('missing date on a producer', W.format('es-yecla'), lambda p: first(p)['source'].pop('accessed'), 'no reading date'),
    ('old list that hides its year', W.format('it-chianti'), lambda p: p['producers'].__setitem__('selection_note', 'A selection of well-known producers.'), 'does not say so'),
    ('magazine list passed off as official', W.format('in-nashik'), lambda p: p['producers'].__setitem__('selection_note', 'A selection.'), 'comes from a magazine'),
    ('list year misread', 'data/web/list_dates.json', lambda d: d.update({k: '1999' for k in list(d)[:1]}), 'nowhere on the source'),
    ('list year left out', 'data/web/list_dates.json', lambda d: d.pop(next(iter(d))), 'does not have'),
    ('repeated producer', W.format('es-yecla'), lambda p: p['producers']['list'].append(first(p)), 'same producer twice'),
    ('repeated producer, spelled differently', W.format('za-stellenbosch'), lambda p: p['producers']['list'].append({**first(p), 'name': 'The Kanonkop', 'website': None}), 'same producer twice'),
    ('one website for two producers', W.format('za-stellenbosch'), lambda p: p['producers']['list'][1].__setitem__('website', first(p)['website']), 'one website for two'),
    ('plain-http website', W.format('za-stellenbosch'), lambda p: first(p).__setitem__('website', 'http://www.kanonkop.co.za/'), 'not https'),
]


def gate(root): return subprocess.run([sys.executable, str(ROOT / 'tests/facts_gate.py'), '--root', str(root)], capture_output=True, text=True)


def main():
    wrong = []
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        for d in ('data/curated', 'data/wines'): shutil.copytree(ROOT / d, t / d)
        (t / 'data/web').mkdir(); shutil.copy(ROOT / 'data/web/list_dates.json', t / 'data/web')
        (t / 'tests').mkdir(); shutil.copy(ROOT / 'tests/facts_reviewed.json', t / 'tests')
        r = gate(t)
        if r.returncode: sys.exit('the unbroken copy already fails:\n' + r.stdout + r.stderr)
        for name, f, breaks, words in CASES:
            before = (t / f).read_bytes(); p = json.loads(before); breaks(p)
            if p == json.loads(before): wrong.append(f'{name}: this case no longer changes anything'); continue
            (t / f).write_text(json.dumps(p, ensure_ascii=False), 'utf8'); r = gate(t); (t / f).write_bytes(before)
            if r.returncode != 1 or words not in r.stdout: wrong.append(f'{name}: not caught ({r.returncode}) {r.stdout[:200]}{r.stderr[-200:]}')
    print(*wrong, sep='\n') if wrong else None
    print(f'facts gate test: {len(CASES) - len(wrong)} of {len(CASES)} broken copies caught'); sys.exit(bool(wrong))


if __name__ == '__main__': main()
