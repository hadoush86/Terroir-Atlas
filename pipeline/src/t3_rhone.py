"""T3-5 extra: Rhône pages whose table of figures in the official French text had come through as a jumble of cut words.

The jumbled table is left out of the French original, and the English under it, which was a machine translation of the same
jumble, becomes a short summary in our own words. Every figure is one that the French text itself states. Vinsobres was
checked too: its figures are a normal list, so it is unchanged. Safe to run again.
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = '[table of figures left out]'
TEXTS = {  # id: start of the table, first words after it (None: our copy stops inside the table), English
    'fr-cotes-du-rhone': (r'TENEUR EN SUCRES TENEUR EN COULEUR', None, None),
    'fr-cotes-du-rhone-villages': (r'TENEUR EN SUCRES TENEUR EN INTENSITÉ', None,
        'Côtes du Rhône Villages: still white, red and rosé wines.\n\nNatural alcohol is at least 12%. Reds hold less than 0.4 g/L of malic acid when bottled.\n\n'
        'Fermentable sugar (glucose and fructose), maximum at bottling: 3 g/L when natural alcohol is at most 14%, 4 g/L above that.\n\n'
        'Volatile acidity, maximum: 14.28 milliequivalents per litre until 1 December of the year after the harvest, or 16.33 for wines aged in wood.\n\n'
        'The original table goes on with later stages and with colour rules; our copy of the text stops there.'),
    'fr-chatillon-en-diois': (r'COULEUR DES VINS TENEUR EN SUCRES', r'-Les vins ne dépassent pas',
        'Châtillon-en-Diois: still white, rosé and red wines, with a natural alcohol of 10.5%.\n\nThe whites are made from Aligoté and Chardonnay. They are dry and fresh, usually with aromas of white flowers and citrus. '
        'The reds are made mainly from Gamay. They are very fruity, sometimes with herbal notes of garrigue, the wild scrub of the south.\n\n'
        'Reds hold at most 0.4 g/L of malic acid when bottled. Fermentable sugar (glucose and fructose), maximum: 3 g/L in reds; in whites and rosés, the total acidity (as tartaric acid) plus 2, and never more than 6 g/L.\n\n'
        'If the must is enriched, total alcohol may not pass 12.5%.'),
    'fr-cotes-du-vivarais': (r'TENEUR EN SUCRES fermentescibles INTENSITÉ', r'Les vins ne dépassent pas',
        'Côtes du Vivarais: still white, red and rosé wines, with at least 11% natural alcohol. Reds hold at most 0.4 g/L of malic acid when bottled.\n\n'
        'Fermentable sugar (glucose and fructose), maximum: 3 g/L in reds with up to 14% natural alcohol, 4 g/L in stronger reds, and 4 g/L in whites and rosés.\n\n'
        'Volatile acidity, maximum: 14.28 milliequivalents per litre with up to 13% natural alcohol, 16.33 above that.\n\nIf the must is enriched, total alcohol may not pass 13%.'),
    'fr-luberon': (r'TENEUR EN SUCRES TENEUR EN ACIDITÉ', None,
        'Luberon: still red, rosé and white wines. Natural alcohol is at least 11.5% for whites and rosés and 12% for reds. Reds hold less than 0.4 g/L of malic acid when bottled.\n\n'
        'Fermentable sugar (glucose and fructose), maximum when sold in bulk: 4 g/L in whites and rosés, 3 g/L in reds with up to 14% natural alcohol, 4 g/L in stronger reds.\n\n'
        'At the same stage, volatile acidity is at most 15.3 milliequivalents per litre. Total sulphur dioxide is at most 175 mg/L in whites and rosés and 150 mg/L in reds.\n\n'
        'A second table sets the figures for bottling; our copy of the text stops there.'),
    'fr-ventoux': (r'TENEUR EN SUCRES FERMENTESCIBLES et stade', r'Les vins ne dépassent pas',
        'Ventoux: still white, red and rosé wines. Natural alcohol is at least 11.5% for whites and rosés and 12% for reds. Reds, apart from Primeur or Nouveau wines, hold less than 0.4 g/L of malic acid when bottled.\n\n'
        'Fermentable sugar (glucose and fructose), maximum at bottling: 4 g/L in whites and rosés, 3 g/L in reds with up to 14% natural alcohol, 4 g/L in stronger reds. Red Primeur or Nouveau must stay below 2 g/L.\n\n'
        'Volatile acidity in Primeur or Nouveau wines is at most 10.2 milliequivalents per litre before bottling.\n\nIf the must is enriched, total alcohol may not pass 13% for whites and rosés; our copy of the text stops at the figure for reds.'),
    'fr-costieres-de-nimes': (r'TENEUR MAXIMALE EN SUCRES FERMENTESCIBLES COULEUR', r'-Les vins présentent un titre',
        'Costières de Nîmes: still red, rosé and white wines, with at least 11.5% natural alcohol. Reds hold at most 0.4 g/L of malic acid when bottled.\n\n'
        'Fermentable sugar (glucose and fructose), maximum at bottling: 3 g/L in reds with up to 14% natural alcohol, 4 g/L in stronger reds, and 4 g/L in rosés and whites.\n\n'
        'Sulphur dioxide at bottling is at most 140 mg/L in reds and 180 mg/L in whites and rosés.\n\n'
        'Colour is measured too. After the malolactic fermentation, reds must reach a colour intensity of at least 6. Rosés must stay between 0.5 and 2.'),
    'fr-hermitage': (r'TITRE ALCOOMÉTRIQUE COULEUR DES VINS', r'Les vins rouges présentent, au stade',
        'Hermitage, also written “l’Hermitage” or without the H: still white and red wines. Only whites may be “vin de paille”, straw wine.\n\n'
        'Natural alcohol is at least 10.5% for reds, 11% for whites and 19.5% for straw wine. Reds hold at most 0.4 g/L of malic acid when bottled.\n\n'
        'Fermentable sugar (glucose and fructose), maximum at bottling, straw wine apart: 3 g/L when natural alcohol is at most 14%, 4 g/L above that.\n\n'
        'Volatile acidity in straw wine is at most 30 milliequivalents per litre.'),
    'fr-rasteau': (None, None,
        'Rasteau: two kinds of wine carry this name. One is the still red. The other is vin doux naturel, a sweet wine: “ambré”, “blanc”, “grenat”, “rosé” or “tuilé”.\n\n'
        'For the still red, natural alcohol is at least 12.5%, and total alcohol may not pass 14% if the must is enriched. At bottling it holds at most 0.4 g/L of malic acid.\n\n'
        'Fermentable sugar (glucose and fructose), maximum: 3 g/L when natural alcohol is at most 14%, 4 g/L above that.\n\n'
        'Volatile acidity, maximum: 14.28 milliequivalents per litre until 1 December of the year after the harvest, then 16.33. For wines aged in wood it is 16.33 from the start.\n\n'
        'Our copy of the text stops before the sweet wines.'),
}


def main():
    for rid, (start, after, text) in TEXTS.items():
        p = ROOT / f'data/regions/{rid}.json'
        raw = p.read_text()
        d = json.loads(raw)
        w = d['official_texts']['wine']
        o = w['original']
        if start and OUT not in o:
            a = re.search(start, o).start()
            rest = o[a:]
            b = re.search(after, rest).start() if after else len(rest)
            o = o[:a] + OUT + (' ' + rest[b:] if after else ' …')
        if rid == 'fr-rasteau':  # the raised “er” of 1er had dropped to the front of each line
            o = re.sub(r'\ber •', '•', o).replace('1 décembre', '1er décembre').replace(' : er', ' :').replace('; er', ';')
        w['original'] = o
        if text:
            w.update(text=text, machine_translated=True, translated_by='editorial')  # shown as “translated for this atlas”
            for x in w['sources']:
                x['note'] = x['note'].replace('Machine translation (Argos Translate, offline) of', 'Summed up in English for this atlas from')
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
        print(rid, '|', o[-330:])


if __name__ == '__main__':
    main()
