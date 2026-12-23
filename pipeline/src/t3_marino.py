"""T3-5 extra: Marino (Italy) and the name Petite Arvine, both reported by the reviewer.

Marino: the main grapes stood in the order of the EU single document, so Beginner showed three minor grapes. The official
rules (article 2) name Malvasia Bianca di Candia first, at 50% or more, so it now leads. Trebbiano Verde (Verdicchio) had
been labelled “Trebbiano di Soave”. The two official texts had come through as machine English; each is now a short summary
in our own words, holding only what the Italian text says.
Petite Arvine: VIVC lists the name under Silvaner too, but it is a grape of its own (VIVC 664, Arvine Petite). Silvaner no
longer answers to “Petite Arvine” or “Arvine” in the search. “Grande Arvine”, an old name of Silvaner, stays.
Run it before build_curated.py. Safe to run again.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ORDER = ['malvasia-bianca-di-candia', 'malvasia-del-lazio', 'verdicchio-bianco', 'bellone', 'greco', 'bombino-bianco']
WINE = ('Marino: white wines, also as Classico, Superiore and Classico Superiore. Each can be dry (secco), off-dry (abboccato), medium-sweet (amabile) or sweet (dolce).\n\n'
        'Colour: straw yellow. Smell: delicately winey with a hint of fruit, and in Superiore and Classico perhaps a hint of wood. '
        'Taste: harmonious, velvety and pleasantly fruity, perhaps with a slightly bitter aftertaste.\n\n'
        'Total alcohol is at least 10.5%, or 12% for Superiore. Total acidity is at least 4.5 g/L and dry extract at least 15 g/L.\n\nOur copy of the text stops there.')
LAND = ('The vineyards lie on the north-western slopes of the old Lazio volcano and face west, south-west and south. The place is airy and bright, and the volcanic soil drains well by itself.\n\n'
        'Vines have been grown on this land, the ancient “Ferentum”, for more than a thousand years, as many documents show, and they have stayed its main crop. '
        'The rules see the link between nature, people and the character of the wine in this history.')
ARVINE = ('PETITE ARVINE', 'ARVINE')


def edit(path, fn, indent=None):
    p = ROOT / path
    raw = p.read_text()
    d = json.loads(raw)
    fn(d)
    p.write_text(json.dumps(d, ensure_ascii=False, **({'indent': indent} if indent else {'separators': (',', ':')})) + ('\n' if raw.endswith('\n') else ''))


def region(d):
    g = d['grapes']
    assert set(ORDER) == set(g['principal'])
    g['principal'] = ORDER
    g['spec_names']['verdicchio-bianco'] = 'Trebbiano Verde'
    g['note'] = g['note'].replace('Main grapes as the single document lists them.', 'Main grapes as the single document lists them, with Malvasia Bianca di Candia first because article 2 asks for at least 50% of it.')
    for k, text in (('wine', WINE), ('link', LAND)):
        t = d['official_texts'][k]
        t.update(text=text, machine_translated=True, translated_by='editorial')  # shown as “translated for this atlas”
        for s in t['sources']:
            s['note'] = s['note'].replace('Machine translation (Argos Translate, offline) of', 'Summed up in English for this atlas from')


def wines(d):
    m = {x['id']: x for x in d['styles']['main_grapes']}
    d['styles']['main_grapes'] = [m[i] for i in ORDER]
    d['styles']['note'] = d['styles']['note'].replace(
        'No grape shares are given;', 'The production rules ask for at least 50% Malvasia Bianca di Candia, and at least 85% of the named grape in a varietal wine;')


def silvaner(d):
    for s in d['synonyms']:
        if s['name'] in ARVINE:
            s.update(search=False, conflicts_with='VIVC 664', curated_note='VIVC lists the name here too, but Petite Arvine is a variety of its own (VIVC 664).')


def search(d):
    e = next(e for e in d if e['k'] == 'grape' and e['id'] == 'silvaner-gruen')
    e['n'] = [n for n in e['n'] if n.upper() not in ARVINE]


if __name__ == '__main__':
    edit('data/regions/it-marino.json', region, 1)
    edit('data/wines/it-marino.json', wines)
    edit('data/grapes/silvaner-gruen.json', silvaner, 1)
    edit('data/web/search.json', search)
    print('Marino and Petite Arvine done')
