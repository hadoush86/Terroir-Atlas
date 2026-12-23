"""After T3-5: the two leftovers the user asked for.

1. Sixteen more French pages (outside the Rhône) whose table of figures had been flattened into the running text. As in
   t3_rhone.py, the table is left out of the French original and the machine English becomes a short summary in our own
   words, holding only figures the French text states. Alsace already had its own English.
2. Names that VIVC lists under one grape while the atlas uses them as the main name of another (“Savagnin” under
   Gewürztraminer, “Trousseau” under Tempranillo). The other grape no longer answers to them; its Expert page lists them as
   the name of a different variety. KEEP holds the pairs where the name is in real use for both.
Safe to run again.
"""
import json, re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = '[table of figures left out]'
STOP = '\n\nOur copy of the text stops there.'
MALIC = 'Reds hold at most 0.4 g/L of malic acid when bottled.'
EU = 'Limits for total acidity, volatile acidity and sulphur dioxide are those of EU law.'
SUGAR = 'Fermentable sugar (glucose and fructose), maximum'
BURG = f'{SUGAR} in finished wines: 2 g/L in reds; 3 g/L in whites, or 4 g/L when their total acidity is at least 55.10 milliequivalents per litre'


def cote(name, taste, stop=STOP):
    return (f'{name}: dry still white and red wines. Natural alcohol is at least 11% for whites and 10.5% for reds. If the must is enriched, total alcohol may not pass 13.5%. {MALIC}\n\n'
            f'{BURG}. {EU}\n\n{taste}{stop}')


TEXTS = {  # id: [(start of a table, first words after it)], English
    'fr-ajaccio': ([(r'TITRE ALCOOMÉTRIQUE volumique COULEUR', r'-Les vins rouges présentent')],
        f'Ajaccio: still red, rosé and white wines, all dry. Natural alcohol is at least 11.5% for whites and rosés and 12% for reds. {MALIC}\n\n'
        f'{SUGAR} after fermentation: 4 g/L with up to 14% natural alcohol, 5 g/L above that. Volatile acidity at bottling is at most 14 milliequivalents per litre in whites and rosés and 16 in reds. Limits for total acidity and sulphur dioxide are those of EU law.\n\n'
        f'The rosés, made mainly from Sciaccarello and Grenache, are elegant and fine, with fruity, spicy or even mineral notes.{STOP}'),
    'fr-alsace': ([(r'APPELLATION D’ORIGINE Titre alcoométrique', r'Les vins ne dépassent pas'), (r'APPELLATION D’ORIGINE CONTRÔLEE Titre', r'Les vins susceptibles')], None),
    'fr-bellet': ([(r'COULEUR DES VINS TITRE', r'Caractéristiques organoleptiques')],
        f'Bellet: still red, rosé and white wines. Natural alcohol is at least 11% for reds and rosés and 11.5% for whites. {MALIC} {SUGAR} after fermentation: 3 g/L. {EU}\n\n'
        'Reds and rosés come mainly from two local grapes, Fuella Nera and Braquet, sometimes with Grenache and Cinsaut. The reds are fruity, with notes of cherry, wild rose and spice; they are fine, with tannins that are clearly there but soft. '
        f'The rosés are fine too, with scents of wild flowers, old roses and violet, and a hint of iodine in the mouth. The whites are marked by Vermentino.{STOP}'),
    'fr-bordeaux': ([(r'APPELLATION D’ORIGINE CONTRÔLEE, Titre', r'-Les vins blancs avec sucres'), (r'Bordeaux vins Paramètres', r'\*Cette teneur')],
        'Bordeaux: still wines, mostly red, also rosé and white. The whites may be dry or keep some sugar.\n\n'
        'Natural alcohol is at least 10.5% for reds and for whites with sugar, and 10% for rosés and dry whites. Whites with sugar must reach at least 10% actual alcohol.\n\n'
        'Fermentable sugar (glucose and fructose) before bottling: at most 3 g/L in reds, rosés and dry whites; more than 5 and up to 60 g/L in whites with sugar. For rosés and dry whites the limit can rise to 5 g/L, depending on their total acidity.\n\n'
        'Volatile acidity is at most 13.26 milliequivalents per litre in all of them. Total sulphur dioxide is at most 140 mg/L in reds, 180 in rosés and dry whites, and 250 in whites with sugar. Reds hold less than 0.3 g/L of malic acid.' + STOP),
    'fr-bourgogne': ([(r'TENEUR MAXIMALE EN SUCRES COULEUR', r'e\) -Les teneurs')],
        f'Bourgogne: dry still white, red and rosé wines. Natural alcohol is at least 10.5% for whites and 10.2% for reds and rosés. If the must is enriched, total alcohol may not pass 13% for whites and 13.2% for reds and rosés. {MALIC}\n\n'
        f'{BURG}; 3 g/L in rosés. {EU}\n\nReds and rosés often have fine, velvety tannins and good fruit.{STOP}'),
    'fr-bourgogne-passe-tout-grains': ([(r'TENEUR MAXIMALE EN SUCRES COULEUR', r'e\) -Les teneurs')],
        f'Bourgogne Passe-tout-grains: dry still red and rosé wines. Natural alcohol is at least 10%, and total alcohol may not pass 13% if the must is enriched. {MALIC}\n\n'
        f'{SUGAR} in finished wines: 2 g/L in reds and 3 g/L in rosés. {EU}\n\n'
        'The reds are often quite deep in colour, sometimes with a touch of violet. They have little tannin, much fruit and great finesse. The rosés are clearly fresh. A short ageing keeps this character, and the wines are meant to be drunk young.'),
    'fr-collioure': ([(r'TITRE ALCOOMÉTRIQUE volumique COULEUR', r'La teneur en acide malique'), (r'TENEUR MAXIMALE en sucres COULEUR', r'Les teneurs en acidité volatile')],
        f'Collioure: dry still white, rosé and red wines. Natural alcohol is at least 12% for whites and reds and 11.5% for rosés. Reds hold at most 0.4 g/L of malic acid when ready for sale.\n\n'
        f'{SUGAR} when ready for sale: 3 g/L in reds with up to 14% natural alcohol, and 4 g/L in stronger reds, rosés and whites. {EU}\n\n'
        f'The reds are deep in colour, with intense aromas that often recall ripe fruit and spices. They are generous and rich, with good tannins that let them keep well.{STOP}'),
    'fr-cote-de-beaune': ([(r'TENEUR MAXIMALE EN SUCRES COULEUR', r'e\) -Les teneurs')],
        cote('Côte de Beaune', 'The reds are often tender, supple and fine, with notes of small red fruits and a good acidity that lets them age a little. The whites are often quite supple, sometimes rich, but always with good acidity. They develop floral and mineral aromas.', '')),
    'fr-cote-de-nuits-villages': ([(r'TENEUR MAXIMALE EN SUCRES COULEUR', r'e\) -Les teneurs')],
        cote('Côte de Nuits-Villages', 'The reds often have velvety tannins and fresh, tasty fruit. They are at their best after a few years, sometimes with notes of liquorice and forest floor.')),
    'fr-coteaux-bourguignons': ([(r'TENEUR MAXIMALE EN SUCRES COULEUR', r'e\) -Les teneurs')],
        f'Coteaux Bourguignons: dry still white, red and rosé wines. Natural alcohol is at least 10%. If the must is enriched, total alcohol may not pass 12.5% for whites and 13% for reds and rosés. {MALIC}\n\n'
        f'{BURG}; 3 g/L in rosés. {EU}\n\nReds and rosés are very fruity, with quite fine tannins, and can show great finesse. The whites are generally floral and fresh. A short ageing keeps this character.{STOP}'),
    'fr-cotes-de-toul': ([(r'TITRE ALCOOMÉTRIQUE volumique COULEUR', r'Les vins ne dépassent pas'), (r'COULEUR DES VINS TITRE alcoométrique', r'La fermentation malolactique')],
        'Côtes de Toul: still white, “gris” (a pale rosé) and red wines. Natural alcohol is at least 9.5% for gris, 10% for whites and 10.5% for reds. If the must is enriched, total alcohol may not pass 12%, 12.5% and 13% in the same order.\n\n'
        f'Reds go through malolactic fermentation. {MALIC}\n\n{SUGAR} after fermentation: 3 g/L in reds. In whites and gris it may be up to 2 g/L more than the total acidity (as tartaric acid), and never more than 8 g/L. {EU}{STOP}'),
    'fr-graves-de-vayres': ([(r'COULEUR DES VINS TITRE', r'Les vins rouges ne dépassent pas')],
        'Graves de Vayres: still red and white wines. Natural alcohol is at least 10.5% for reds and dry whites. For the other whites it is at least 11%, with at least 10.5% actual alcohol.\n\n'
        f'If the must is enriched, total alcohol may not pass 13.5% for reds, 13% for dry whites and 15% for the other whites. Reds hold at most 0.3 g/L of malic acid when sold.{STOP}'),
    'fr-limoux': ([(r'TENEUR MAXIMALE EN SUCRES FERMENTESCIBLES COULEUR', r'e\) -Les lots')],
        'Limoux: still white and red wines, and white sparkling wines, some of them of the aromatic type.\n\n'
        'Natural alcohol is 12% for still wines, 9.5% for the sparkling Blanquette de Limoux and 10% for the sparkling “méthode ancestrale”, which must reach at least 6% actual alcohol.\n\n'
        f'{SUGAR} in still wines ready for sale: 3 g/L in reds with up to 14% natural alcohol, and 4 g/L in stronger reds and in whites. Still reds hold at most 0.4 g/L of malic acid.{STOP}'),
    'fr-macon': ([(r'TENEUR MAXIMALE EN SUCRES COULEUR', r'Les vins rouges présentent, au stade')],
        f'Mâcon: dry still white, red and rosé wines. Natural alcohol is at least 10%. If the must is enriched, total alcohol may not pass 12.5% for whites and 13% for reds and rosés. {MALIC}\n\n'
        f'{BURG}; 3 g/L in rosés. {EU}\n\nWines sold as “primeur” or “nouveau” hold at most 10.2 milliequivalents per litre of volatile acidity before bottling.{STOP}'),
    'fr-morey-saint-denis': ([(r'TENEUR MAXIMALE EN SUCRES COULEUR', r'e\) -Les teneurs')],
        cote('Morey-Saint-Denis', 'The reds are ruby in colour. Their velvety tannins and balanced acidity give them great finesse, and young wines often smell of small red and black fruits. The whites are well balanced, powerful and ample, with great elegance.')),
    'fr-patrimonio': ([(r'TITRE ALCOOMÉTRIQUE volumique COULEUR', r'Les vins rouges présentent, au stade')],
        f'Patrimonio: still red, rosé and white wines. Natural alcohol is at least 11% for whites, 11.5% for rosés and 12% for reds. {MALIC}\n\n'
        f'{SUGAR} after fermentation: 4 g/L with up to 14% natural alcohol, 5 g/L above that. {EU}\n\n'
        f'Reds are 40% of the production. They are made from at least 90% Nielluccio, which gives them a firm, tannic frame and a good capacity to age. They are deep in colour, from bright red to ruby or garnet, and their natural alcohol is often high, above 13%.{STOP}'),
}
KEEP = {('BOAL', 'malvasia-fina'), ('BIANCHETTA GENOVESE', 'albarola'), ('CHASSELAS', 'chasselas-rose'), ('GROLLEAU', 'grolleau-gris'), ('SILVANER', 'silvaner-rot'),
        ('ESPADEIRO', 'espadeiro-tinto'), ('ESPADEIRO', 'camaraou-noir'), ('SCHIAVA', 'schiava-lombarda'), ('VERDUZZO', 'verduzzo-trevigiano'), ('MTSVANE', 'goruli-mtsvane'),
        ('PIQUEPOUL', 'folle-blanche'), ('GRECHETTO', 'pignoletto'), ('RIBIER', 'alphonse-lavallee')}


def texts():
    for rid, (tables, text) in TEXTS.items():
        p = ROOT / f'data/regions/{rid}.json'
        raw = p.read_text()
        d = json.loads(raw)
        w = d['official_texts']['wine']
        o = w['original']
        if OUT not in o:
            for start, after in tables:
                a = re.search(start, o).start()
                b = a + re.search(after, o[a:]).start()
                o = o[:a] + OUT + ' ' + o[b:]
        w['original'] = o
        if text:
            w.update(text=text, machine_translated=True, translated_by='editorial')  # shown as “translated for this atlas”
            for x in w['sources']:
                x['note'] = x['note'].replace('Machine translation (Argos Translate, offline) of', 'Summed up in English for this atlas from')
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))


def grape_names():
    files = {p: p.read_text() for p in sorted((ROOT / 'data/grapes').glob('*.json'))}
    G = {p: json.loads(t) for p, t in files.items()}
    G = {p: g for p, g in G.items() if isinstance(g, dict) and 'synonyms' in g}
    main = defaultdict(list)
    for g in G.values():
        main[g['display_name'].upper()].append(g)
    s = json.loads((ROOT / 'data/web/search.json').read_text())
    entry = {e['id']: e for e in s if e['k'] == 'grape'}
    n = 0
    for p, g in G.items():
        gone = []
        for x in g['synonyms']:
            owners = [o for o in main.get(x['name'].upper(), []) if o['id'] != g['id']]
            if x['search'] and owners and g['display_name'].upper() != x['name'].upper() and (x['name'], g['id']) not in KEEP:
                o = owners[0]
                x.update(search=False, conflicts_with=f"VIVC {o['vivc']}", curated_note=f"VIVC lists the name here too, but it is the usual name of another variety, {o['display_name']} (VIVC {o['vivc']}).")
                gone.append(x['name'].lower())
        if gone:
            n += len(gone)
            if g['id'] in entry:
                entry[g['id']]['n'] = [m for m in entry[g['id']]['n'] if m not in gone]
            p.write_text(json.dumps(g, ensure_ascii=False, indent=1) + ('\n' if files[p].endswith('\n') else ''))
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))
    print(n, 'names taken out')


if __name__ == '__main__':
    texts()
    grape_names()
